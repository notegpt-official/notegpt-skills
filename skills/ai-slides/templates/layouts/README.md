# Layout Templates

**Layout = structure-only template.** Captures canvas, page structure, page types, and SVG roster — but **no identity segment** (color / typography / logo / voice / icon style). Layered identity comes from `templates/brands/` or is decided per-deck in Planning's Design Confirmation. Combine a separate brand directory when identity is required.

Single source of truth for what layouts exist: [`layouts_index.json`](./layouts_index.json) (`layout_id → { summary, canvas_format, page_count, page_types }`). This README explains the kind; it does **not** enumerate layouts.

Full data model: [`docs/zh/templates-architecture.md`](../../../../docs/zh/templates-architecture.md).

---

## Role in generation

The main pipeline proceeds directly from project initialization to Planning. Layouts remain reference assets; there is no separate template selection or installation step. The Planning records the confirmed page structures in the design spec and execution lock.

`layouts_index.json` supports library discovery when needed.

## design_spec.md schema

Layouts write **structure-only segments**. Identity sections (Color Scheme / Typography / Logo / Voice / Icon Style) are forbidden — those belong to brands. Minimum schema:

```markdown
---
layout_id: <slug>
kind: layout
summary: <one-line use cases>
canvas_format: ppt169
page_count: 5
page_types: [cover, toc, chapter, content, ending]
---

# [Template Name] - Design Specification

## I. Template Overview         # Use cases / Design intent
## II. Canvas Specification     # Format / Dimensions / viewBox / Margins
## III. Page Structure          # Layout grid / Decorative DNA / Navigation
## IV. Page Types               # Per-page role descriptions
## V. SVG Page Roster           # File list + per-file purpose
```

Layouts may include additional supporting sections (Layout Patterns, Spacing Guidelines, SVG Technical Constraints, Placeholder Specification, Usage Notes). Do **not** include Color Scheme or Typography sections — those are identity-segment fields owned by `templates/brands/`.

---

## Standard file set per layout directory

| Filename | Required | Purpose |
|----------|----------|---------|
| `design_spec.md` | Yes | Layout schema spec (frontmatter + structure sections) |
| `01_cover.svg` | Yes | Cover page |
| `02_toc.svg` | Optional | Table of contents |
| `02_chapter.svg` | Yes | Chapter page |
| `03_content.svg` | Yes | Content page |
| `04_ending.svg` | Yes | Ending page |

All SVGs use `viewBox="0 0 1280 720"` for ppt169.

---

## Placeholder convention

Templates use `{{PLACEHOLDER}}` to mark replaceable content. Common slots include `{{TITLE}}`, `{{PAGE_TITLE}}`, `{{CHAPTER_TITLE}}`, and `{{CONTENT_AREA}}`. Templates with intentionally different vocabulary declare a `placeholders:` block in `design_spec.md` frontmatter to silence advisory warnings.

---

## SVG technical constraints

See [`shared-standards.md`](../../references/shared-standards.md) for the authoritative ban list (PPT incompatibilities, raw-character rules, clipPath conditional allowance, etc.). Layouts must comply.
