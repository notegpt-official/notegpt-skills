#!/usr/bin/env python3
"""AI Slides - SVG Text Geometry

Estimate visible text and validate root-coordinate module regions.
Usage: imported by svg_quality_checker.py; standard library only.
See references/shared-standards.md for the data-pptx-bounds authoring contract.
"""

from __future__ import annotations

import math
import re
from xml.etree import ElementTree as ET

from svg_to_pptx.drawingml_utils import (
    estimate_text_runs_width,
    matrix_multiply,
    parse_transform_matrix,
    transform_point,
)

_IDENTITY = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)
_NON_VISUAL = {'defs', 'clipPath', 'mask', 'filter', 'marker', 'symbol', 'metadata', 'title', 'desc'}
_NUMBER = re.compile(r'[-+]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][-+]?\d+)?(?:px)?')
_DEFAULTS = {'font-size': '16', 'font-weight': '400', 'font-family': 'Arial, Microsoft YaHei',
             'text-anchor': 'start', 'visibility': 'visible', 'fill': '#000000', 'letter-spacing': '0'}


def _hidden(style):
    try:
        return style.get('display') == 'none' or float(style.get('opacity', '1')) == 0
    except ValueError:
        return style.get('display') == 'none'


def _tag(elem):
    return elem.tag.rsplit('}', 1)[-1]


def _style(elem, inherited):
    values = dict(inherited)
    values.update(elem.attrib)
    for declaration in elem.get('style', '').split(';'):
        if ':' in declaration:
            key, value = declaration.split(':', 1)
            values[key.strip()] = value.strip()
    return values


def _number(raw):
    if raw is None or not _NUMBER.fullmatch(str(raw).strip()):
        raise ValueError('Expected one finite SVG coordinate or size')
    value = float(str(raw).strip().removesuffix('px'))
    if not math.isfinite(value):
        raise ValueError('Expected a finite SVG number')
    return value


def _matrix(parent, elem):
    raw = elem.get('transform', '')
    # Do not silently measure transforms the exporter cannot represent.
    remainder = re.sub(r'(?:matrix|translate|scale|rotate)\s*\([^)]*\)', '', raw)
    if remainder.strip(' ,\t\r\n'):
        raise ValueError('Unsupported transform')
    for name, arguments in re.findall(r'(\w+)\s*\(([^)]*)\)', raw):
        parts = [value for value in re.split(r'[\s,]+', arguments.strip()) if value]
        if len(parts) not in {'matrix': (6,), 'translate': (1, 2), 'scale': (1, 2), 'rotate': (1, 3)}[name]:
            raise ValueError('Invalid transform arguments')
        for value in parts:
            _number(value)
    matrix = matrix_multiply(parent, parse_transform_matrix(raw))
    if not all(math.isfinite(value) for value in matrix):
        raise ValueError('Non-finite transform')
    return matrix


def _label(elem):
    snippet = re.sub(r'\s+', ' ', ''.join(elem.itertext())).strip()[:24]
    return elem.get('id') or f'{_tag(elem)} {snippet!r}'


def _text_boxes(text, inherited, matrix):
    """Return raw and wrapping-headroom rectangles for each positioned line."""
    boxes = []
    runs = []
    x = _number(text.get('x', '0'))
    y = _number(text.get('y', '0'))
    anchor = inherited.get('text-anchor', 'start')

    def flush():
        nonlocal x, runs
        if not runs:
            return
        if text.get('{http://www.w3.org/XML/1998/namespace}space') != 'preserve':
            runs[0]['text'] = runs[0]['text'].lstrip(' ')
            runs[-1]['text'] = runs[-1]['text'].rstrip(' ')
        if not any(run['text'].strip() for run in runs):
            runs = []
            return
        size = max(run['font_size'] for run in runs)
        widths = [estimate_text_runs_width(runs, include_headroom=flag) for flag in (False, True)]
        pair = []
        for width in widths:
            left = x - (width / 2 if anchor == 'middle' else width if anchor == 'end' else 0)
            corners = [transform_point(matrix, px, py)
                       for px in (left, left + width) for py in (y - size * 0.85, y + size * 0.35)]
            pair.append((min(px for px, _ in corners), min(py for _, py in corners),
                         max(px for px, _ in corners), max(py for _, py in corners)))
        boxes.append(pair)
        x += widths[0]
        runs = []

    def append(raw, style):
        if not raw:
            return
        size = _number(style.get('font-size', '16'))
        if size <= 0:
            raise ValueError('Non-positive font size')
        if style.get('writing-mode', 'horizontal-tb') not in ('horizontal-tb', 'lr', 'lr-tb'):
            raise ValueError('Vertical text requires visual review')
        if style.get('direction', 'ltr') != 'ltr':
            raise ValueError('RTL text requires visual review')
        if style.get('visibility') in ('hidden', 'collapse') or _hidden(style):
            raise ValueError('Partially hidden text requires visual review')
        # SVG collapses XML whitespace, not explicit NBSP or narrow NBSP.
        preserve = text.get('{http://www.w3.org/XML/1998/namespace}space') == 'preserve'
        value = raw if preserve else re.sub(r'[ \t\r\n]+', ' ', raw)
        runs.append({'text': value, 'font_size': size, 'font_weight': style.get('font-weight', '400'),
                     'font_family': style.get('font-family', ''),
                     'letter_spacing': _number(style.get('letter-spacing', '0'))})

    def visit(elem, style, is_root=False):
        nonlocal x, y, anchor
        if not is_root:
            if _tag(elem) != 'tspan' or elem.get('transform') or elem.get('rotate'):
                raise ValueError('Unsupported inline text geometry')
            if elem.get('dx') is not None and not any(elem.get(key) for key in ('x', 'y', 'dy')):
                raise ValueError('Inline dx requires visual review')
            if any(elem.get(key) is not None for key in ('x', 'y', 'dy', 'dx')):
                flush()
                x = _number(elem.get('x')) if elem.get('x') is not None else x
                y = _number(elem.get('y')) if elem.get('y') is not None else y
                x += _number(elem.get('dx', '0'))
                y += _number(elem.get('dy', '0'))
            anchor = style.get('text-anchor', anchor)
        append(elem.text, style)
        for child in elem:
            visit(child, _style(child, style))
            append(child.tail, style)

    x += _number(text.get('dx', '0'))
    y += _number(text.get('dy', '0'))
    visit(text, inherited, True)
    flush()
    return boxes


def check_text_geometry(root: ET.Element, result: dict, *, template_mode: bool = False) -> None:
    """Check text against page/module bounds and declared peer modules for overlap."""
    try:
        values = [float(value) for value in re.split(r'[\s,]+', root.get('viewBox', '').strip())]
        if len(values) != 4 or not all(math.isfinite(value) for value in values):
            return  # The root viewBox validator owns this error.
        x, y, width, height = values
        if width <= 0 or height <= 0:
            return
        canvas = (x, y, x + width, y + height)
    except ValueError:
        return

    modules = []
    for group in root:
        raw = group.get('data-pptx-bounds')
        style = _style(group, _style(root, _DEFAULTS))
        if _tag(group) != 'g' or raw is None or _hidden(style) or style.get('visibility') == 'hidden':
            continue
        try:
            parts = [_number(value) for value in re.split(r'[\s,]+', raw.strip())]
            if len(parts) != 4 or parts[2] <= 0 or parts[3] <= 0:
                raise ValueError('Non-positive module extent')
            gx, gy, gw, gh = parts
            bounds = (gx, gy, gx + gw, gy + gh)
            modules.append((group, bounds))
        except ValueError:
            result['errors'].append(f'{_label(group)} requires finite positive data-pptx-bounds="x y width height"')

    def overflow(inner, outer):
        return (max(0, outer[0] - inner[0], inner[2] - outer[2]),
                max(0, outer[1] - inner[1], inner[3] - outer[3]))

    for group, bounds in modules:
        if max(overflow(bounds, canvas)) > 1:
            result['errors'].append(f'Module {_label(group)} exceeds the root viewBox; move or resize its region')
    for idx, (first, bounds) in enumerate(modules):
        for second, other in modules[idx + 1:]:
            # Backgrounds and intentional overlay layers are not peer content modules.
            if any(elem.get('data-pptx-role') in ('background', 'decoration', 'overlay')
                   for elem in (first, second)):
                continue
            iw = min(bounds[2], other[2]) - max(bounds[0], other[0])
            ih = min(bounds[3], other[3]) - max(bounds[1], other[1])
            if iw > 1 and ih > 1:
                result['errors'].append(
                    f'Modules {_label(first)} and {_label(second)} overlap by {iw:.1f} x {ih:.1f}px; '
                    'separate peer regions or mark an intentional overlay')

    module_by_id = {id(group): bounds for group, bounds in modules}

    def walk(elem, inherited, parent_matrix, module=None, hidden=False, unresolved=False):
        if _tag(elem) in _NON_VISUAL:
            return
        style = _style(elem, inherited)
        hidden = hidden or _hidden(style)
        if hidden:
            return
        # Nested SVG viewports and clipping need a full renderer to verify ink bounds.
        clipped = elem.get('clip-path') not in (None, '', 'none')
        unresolved = unresolved or (_tag(elem) == 'svg' and elem is not root) or clipped
        try:
            matrix = _matrix(parent_matrix, elem)
        except (ValueError, OverflowError):
            matrix, unresolved = parent_matrix, True
        module = module_by_id.get(id(elem), module)
        if _tag(elem) == 'text' and style.get('visibility') not in ('hidden', 'collapse'):
            if not ''.join(elem.itertext()).strip():
                return
            try:
                if (unresolved or elem.get('rotate') or elem.get('textLength')
                        or style.get('dominant-baseline') not in (None, 'auto', 'alphabetic')):
                    raise ValueError('Unresolved text geometry')
                boxes = _text_boxes(elem, style, matrix)
            except (ValueError, OverflowError):
                result['warnings'].append(
                    f'Cannot estimate text bounds for {_label(elem)}; inspect its positioning visually')
                return
            for raw, padded in boxes:
                if max(overflow(raw, canvas)) > 1:
                    result['errors'].append(f'Text {_label(elem)} exceeds the root viewBox; move or reflow it')
                    break
                if module is not None:
                    ox, oy = overflow(padded, module)
                    ratio = max(ox / (module[2] - module[0]), oy / (module[3] - module[1]))
                    if max(ox, oy) > 1:
                        severity = 'errors' if ratio > 0.05 else 'warnings'
                        result[severity].append(
                            f'Text {_label(elem)} exceeds its module region ({ratio:.1%}); '
                            'expand into free space or reflow')
                        break
            return
        for child in elem:
            walk(child, style, matrix, module, hidden, unresolved)

    walk(root, _DEFAULTS, _IDENTITY)
    if not template_mode:
        for group in root:
            if _tag(group) == 'g' and group.get('data-pptx-bounds') is None and any(
                _tag(child) == 'text' for child in group.iter()
            ):
                result['warnings'].append(
                    f'Module {_label(group)} has no data-pptx-bounds; '
                    'page text is checked, module fit/overlap is unverified')
