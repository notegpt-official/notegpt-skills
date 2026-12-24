#!/usr/bin/env python3
"""
AI Slides - Visual Review Renderer

Renders project SVGs to 1280x720 PNGs that use Chromium font fallback
(inlined <use data-icon>, resolved <image href>, full font fallback including CJK).
The pure renderer for the visual-review workflow — does not edit SVGs, does not
interpret the rubric.

Backend: Playwright (Chromium). The cairosvg backend was evaluated and rejected
because cairo's text API has no font-fallback chain — CJK characters render as
tofu boxes for any deck whose font-family list relies on system fallback.

Usage:
    python3 scripts/visual_review.py <project_path>
    python3 scripts/visual_review.py <project_path> --pages 02 03

Exit codes (per references/visual-review.md §7):
    0 — all requested pages rendered
    2 — project input missing or invalid
    3 — rendering backend (playwright + chromium) missing or unable to launch
    4 — one or more page-level render failures (details in stderr)

Output: JSON summary printed to stdout, PNGs written to <project>/.preview/.
"""

from __future__ import annotations

import argparse
import io
import json
import os
import sys
import time
import tempfile
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit
from contextlib import contextmanager, redirect_stdout
from pathlib import Path


# Histogram threshold: PNG counts as "all background" if a single quantized
# color bucket holds >= ALL_BG_THRESHOLD of pixels. Guards against blank
# renders without false-firing on legitimate sparse dark layouts.
ALL_BG_THRESHOLD = 0.99


def _safe_print(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


@contextmanager
def file_lock(lock_path: Path, timeout: float = 30.0):
    """POSIX advisory lock via fcntl. Falls back to lockless on Windows."""
    try:
        import fcntl
    except ImportError:
        yield
        return

    lock_path.parent.mkdir(parents=True, exist_ok=True)
    fp = open(lock_path, 'w')
    deadline = time.monotonic() + timeout
    while True:
        try:
            fcntl.flock(fp.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
            break
        except BlockingIOError:
            if time.monotonic() >= deadline:
                fp.close()
                raise TimeoutError(f"render lock contended for {timeout}s at {lock_path}")
            time.sleep(0.1)
    try:
        fp.write(str(os.getpid()))
        fp.flush()
        yield
    finally:
        fcntl.flock(fp.fileno(), fcntl.LOCK_UN)
        fp.close()
        try:
            lock_path.unlink()
        except FileNotFoundError:
            pass


def is_all_background(png_bytes: bytes) -> bool:
    """Histogram check: quantize each channel to 4 bits, count dominant bucket.
    Returns True only when the PNG is essentially monochrome (blank render)."""
    try:
        from PIL import Image
    except ImportError:
        # PIL not installed — skip this check, the rubric subagent will
        # re-validate visually.
        return False

    img = Image.open(io.BytesIO(png_bytes)).convert('RGB')
    pixels = list(img.getdata())
    total = len(pixels)
    if total == 0:
        return True
    counts: dict[tuple[int, int, int], int] = {}
    for r, g, b in pixels:
        key = (r >> 4, g >> 4, b >> 4)
        counts[key] = counts.get(key, 0) + 1
    dominant = max(counts.values())
    return dominant / total >= ALL_BG_THRESHOLD


def prepare_slide(source: Path, target: Path) -> None:
    """Inline icons in a temporary copy and resolve local image paths."""
    from svg_finalize.embed_icons import DEFAULT_ICONS_DIR, process_svg_file

    target.write_bytes(source.read_bytes())
    with redirect_stdout(sys.stderr):
        process_svg_file(target, DEFAULT_ICONS_DIR)
    tree = ET.parse(target)
    for element in tree.getroot().iter():
        if element.tag.rsplit('}', 1)[-1] != 'image':
            continue
        for attribute in ('href', '{http://www.w3.org/1999/xlink}href'):
            href = element.get(attribute)
            if not href or href.startswith('#') or urlsplit(href).scheme:
                continue
            asset = (source.parent / href).resolve()
            if not asset.is_file():
                raise FileNotFoundError(f'image asset missing: {asset}')
            element.set(attribute, asset.as_uri())
    tree.write(target, encoding='utf-8', xml_declaration=True)


def render_pages(project_path: Path, pages: list[str], preview_dir: Path) -> list[dict]:
    """Render temporary local SVG copies; keep authored SVGs unchanged."""
    from playwright.sync_api import sync_playwright

    preview_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict] = []
    with sync_playwright() as playwright, tempfile.TemporaryDirectory(
        prefix='render-', dir=preview_dir,
    ) as temporary:
        browser = playwright.chromium.launch()
        try:
            context = browser.new_context(viewport={'width': 1280, 'height': 720})
            for page_name in pages:
                rec: dict = {'page': page_name, 'ok': False}
                pg = None
                try:
                    source = project_path / 'svg_output' / page_name
                    target = Path(temporary) / page_name
                    prepare_slide(source, target)
                    pg = context.new_page()
                    pg.goto(target.as_uri(), wait_until='load')
                    pg.evaluate("""async () => {
                        const svg = document.documentElement;
                        svg.style.width = '1280px';
                        svg.style.height = '720px';
                        svg.style.display = 'block';
                        await document.fonts.ready;
                    }""")
                    png_bytes = pg.screenshot(type='png', full_page=False)
                    out_path = preview_dir / f'{Path(page_name).stem}.png'
                    out_path.write_bytes(png_bytes)
                    rec.update(ok=True, path=str(out_path), bytes=len(png_bytes),
                               all_background=is_all_background(png_bytes))
                except Exception as error:
                    rec['error'] = f'{type(error).__name__}: {error}'
                finally:
                    if pg is not None:
                        pg.close()
                records.append(rec)
        finally:
            browser.close()
    return records


def discover_pages(project_path: Path, requested: list[str] | None) -> list[str]:
    svg_dir = project_path / 'svg_output'
    if not svg_dir.is_dir():
        raise FileNotFoundError(f'no svg_output/ in {project_path}')
    all_svgs = sorted(p.name for p in svg_dir.glob('*.svg'))
    if not requested:
        return all_svgs
    selected: list[str] = []
    for token in requested:
        match = next((n for n in all_svgs if n.startswith(token) or n == token), None)
        if match is None:
            raise ValueError(f'no SVG matches token {token!r} in {svg_dir}')
        selected.append(match)
    return selected


def main() -> int:
    parser = argparse.ArgumentParser(
        description='Render project SVGs to PNGs for visual review.',
    )
    parser.add_argument('project_path', help='Path to project directory (contains svg_output/)')
    parser.add_argument(
        '--pages', nargs='+', default=None,
        help='Page tokens to render (default: all SVGs in svg_output/). '
             "Accepts '02', '02_three_steps', or '02_three_steps.svg'.",
    )
    parser.add_argument(
        '--lock-timeout', type=float, default=30.0,
        help='Seconds to wait for render lock (default: 30)',
    )
    args = parser.parse_args()

    project_path = Path(args.project_path).resolve()
    if not project_path.is_dir():
        _safe_print(f'project path not found: {project_path}')
        return 2

    try:
        from playwright.sync_api import sync_playwright  # noqa: F401
    except ImportError:
        _safe_print(
            'playwright not installed. Install with:\n'
            '    pip install playwright\n'
            '    python3 -m playwright install chromium\n'
            '(see skills/ai-slides/workflows/visual-review.md)'
        )
        return 3

    try:
        pages = discover_pages(project_path, args.pages)
    except (FileNotFoundError, ValueError) as e:
        _safe_print(str(e))
        return 2

    preview_dir = project_path / '.preview'
    lock_path = preview_dir / '.render.lock'

    with file_lock(lock_path, timeout=args.lock_timeout):
        try:
            records = render_pages(project_path, pages, preview_dir)
        except Exception as e:  # noqa: BLE001 — browser launch failure
            _safe_print(f'browser session failed: {type(e).__name__}: {e}')
            _safe_print(
                'try:  python3 -m playwright install chromium'
            )
            return 3

    for rec in records:
        if not rec['ok']:
            _safe_print(f"[FAIL] {rec['page']}: {rec.get('error')}")
        elif rec.get('all_background'):
            _safe_print(f"[WARN] {rec['page']}: PNG rendered but is all-background")

    summary = {
        'project': str(project_path),
        'rendered': sum(1 for r in records if r['ok']),
        'failed': sum(1 for r in records if not r['ok']),
        'all_background': sum(1 for r in records if r.get('all_background')),
        'pages': records,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))

    if summary['failed']:
        return 4
    return 0


if __name__ == '__main__':
    sys.exit(main())
