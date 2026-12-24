# SVG Generation Guidelines

> Narrative skeleton and visual aesthetic come from this deck's locked files under `modes/` and `visual-styles/`. Technical constraints are in shared-standards.md.

---

## 1. Template Adherence Rules

### 1.0 Pre-generation Batch Read

**Hard rule**: before the first SVG, batch-read every distinct layout path in `spec_lock.md page_layouts` and every selected chart in `page_charts` or the applicable §VII reference list; skip rejected alternatives. Read a layout's companion design spec only when the selected layout depends on it. Reuse loaded content; reread a reference only when its relevant content is missing or incomplete after compression, it changed, or a new reference is introduced. `spec_lock.md` remains the per-page reference (§2.1).

| Source | Read path |
|---|---|
| Selected layout's companion spec, when needed | Exact path alongside the selected layout |
| SVG path in `page_layouts` | Relative to `${SKILL_DIR}`, or an absolute project/user path |
| Chart reference | Skill library `templates/charts/<chart_name>.svg` |

**Default — fit geometry to typography (may adjust a body block within its existing role band)**: replace template font sizes with the deck's declared role sizes. Keep structural roles consistent across pages. Widen or heighten containers, adjust spacing, and reflow before reducing an overflowing body block within its role band. Preserve authored content and confirmed page count; report unresolved fit for an upstream decision.

**Identity ownership**: sample layout colors, fonts, shadows, and gradients are references. Apply `spec_lock.md` typography/colors and the selected visual style. A layout does not lock source branding; explicit user constraints and an installed brand supply identity.

**Asset paths**: repair an image `href` when installation relocates the same structural asset. Preserve its intended geometry and crop; use source logos only when supplied by the active brand or explicitly required by the user.

### 1.1 Page-Template Mapping Declaration

Before each page, state its layout reference and adaptation strategy:

```text
Template mapping: <exact declared SVG path> (or free design)
Layout strategy: <structure inherited and identity applied>
```

---

## 2. Execution Lock

### 2.1 spec_lock context availability (Mandatory)

**Hard rule**: use the canonical `spec_lock.md` content already in context for each page; read it only when relevant content is absent or incomplete, including after compression. Restore the current page's §IX brief from `design_spec.md` if lost. If the lock is missing, complete Step 3 from resolved decisions before drawing; do not ask again about settled choices.

**Per-block expression**: preserve §IX's expression: render full-sentence blocks as wrapped prose and parallel fragments as bullets/keywords. Never split authored prose into bullets to fit a template. For unspecified texture, infer from the wording and page layout.

- **Prose render recipe**: one `<text>` per paragraph; wrap lines with sibling `<tspan>` that reset `x` to the block's left edge and advance `dy` by the font size × a line-height factor. **Default — line-height by density (may override per content fit)**: ~1.4–1.5× for dense / small-body blocks (CLReq comfortable minimum), 1.6–2.0× for large-type, sparse, or `breathing` blocks. Fit about width ÷ font-size CJK glyphs per line (Latin fits roughly twice that); the last line runs short. Use the body ramp size, not a new one.
- **Template precedence**: when an inherited template slot is a bullet list but the §IX block is prose, the prose wins — widen or reflow the container to hold the paragraph, or drop that card; do not pour the sentence back into the list slot.
- **Mode precedence**: the locked mode shapes voice / register, not §IX's authored titles or page order. When a `§IX` title is a user-authored topic label, keep it — do not upgrade it to an assertion just because the mode (e.g. `pyramid`) favors them; mode title-tendencies apply only to AI-drafted titles.

**Forbidden — values outside the lock**:

- Colors (fill / stroke / stop-color) MUST come from `colors`
- Icons MUST come from `icons.inventory`; library MUST equal `icons.library`
- Font family from `typography`: use the exact `<role>_family` when declared; otherwise use `title_family` for title/subtitle roles and `body_family` for body/support roles, then the declared global `font_family`. Preserve explicit emphasis/code overrides.
- Font sizes follow a **ramp anchored on `typography.body`**, not a closed menu. Use the declared slots when they fit. Intermediate sizes (e.g., 40px hero number, 13px annotation) are allowed if the ratio to `body` falls within the role's band (see `design_spec.md §IV ramp table`). Sizes outside every band require extending the lock first.
- Images MUST reference files listed under `images`; no invented filenames
- Formula PNGs are images with `Acquire Via: formula` / `Status: Rendered`; place them only from the listed file path and never recreate the formula as text.

If a page needs a value not in `spec_lock.md`, surface it — do not silently invent one.

**Per-page layout rhythm — `page_rhythm` section**:

Before drawing each page, look up its entry in `page_rhythm` (key format `P<NN>` matching the page index in §IX of `design_spec.md`) and apply the corresponding layout discipline:

| Tag | Layout discipline |
|-----|-------------------|
| `anchor` | Structural page (cover / chapter / TOC / ending). With a layout, inherit its structure and apply the confirmed identity. In free design, realize the cover's `Cover impact` and the closing page's `Closing impact` from §IX. |
| `dense` | Information-heavy. Card grids, multi-column layouts, KPI dashboards, tables, and charts are all permitted. This is the baseline behavior. |
| `breathing` | Low-density impact page. Avoid **multi-card grid layouts** — do not organize content as multiple parallel rounded containers (3-card row, 4-card KPI grid, 2×2 matrix rendered as cards). Use naked text blocks, dividers, whitespace, or full-bleed imagery as the content structure. Single rounded visual elements (hero image corners, callouts, tags, one emphasis block) are fine — the rule is about grid structure, not about the `rx` attribute. Proportions follow information weight (not a preset ratio). Typical forms: hero quote, single large number with one-line interpretation, full-bleed image with floating caption, section transition. |

**Per-page lookup** - use section 1.0's loaded references:

| Lock field | Entry present | Entry or section absent |
|---|---|---|
| `page_rhythm` | Apply the declared tag above | Complete from the resolved brief before drawing; never invent a tag or default to `dense` |
| `page_layouts` | Inherit the declared SVG structure and apply project identity; resolve skill-relative paths against `${SKILL_DIR}`, preserving absolute paths | Free design, regardless of template files on disk |
| `page_charts` | Adapt `templates/charts/<key>.svg` to project content, colors, typography, and density; preserve visualization type | Consult the spec's Visualization Reference List and Content Outline: the page may have no chart or a custom `no-template-match` chart; omission does not mean no charts |

**Missing declared reference**: correct the path/key from the resolved plan before drawing; do not silently replace it with free design. Calibrate custom data-driven charts too (section 5.1).

---

## 3. Execution Guidelines

- **Proximity**: group related elements with tight spacing; separate unrelated groups
- **Text regions**: declare root-coordinate `data-pptx-bounds` on each top-level content group per [`shared-standards.md`](./shared-standards.md) §4. Check text against the page and module; expand into unused non-overlapping space before reflowing. Mark intentional overlay layers explicitly rather than suppressing unrelated overlap findings.
- **Default text fit**: estimate a CJK character at one font-size unit and ordinary Latin text at roughly half a unit; reserve about 10% width slack. Wrap or shorten AI-authored phrasing before it approaches the region edge; preserve supplied wording by wrapping it. Declare bounds for the actual content region, leaving gaps between peer regions and page chrome. Do not call private converter width helpers for routine line-by-line trials; use concrete checker errors to guide necessary corrections.
- **Default title length**: on a 1280px canvas with a 34-40px page title, aim for at most about 24 CJK characters or 10-12 English words. Put supporting figures and qualifications in the subtitle/body. If the full title is required, reserve a two-line header before placing content; avoid repeated wording trials against a fixed one-line box.
- **Spec adherence**: follow color, layout, canvas format, and typography in the spec
- **Template structure**: inherit only the layout explicitly declared for the page; undeclared pages are free design even when template files exist
- **Main-agent ownership**: SVG generation must run in the main agent (not sub-agents) — pages share upstream context for cross-page visual continuity
- **Generation rhythm**: lock global design context first, then generate pages sequentially in one continuous context. No batched groups (e.g., 5 at a time).
- **First-page check**: follow SKILL.md Step 5 after P01; fix systematic authoring errors before continuing with P02. Keep the final whole-deck check below.
- **Remaining pages**: after P01 passes, author P02 through the last page consecutively, one complete SVG per file write. Do not interleave individual-page checks, preview renders, speculative source inspection, or full-spec rewrites. Perform the whole-deck check once all pages exist; repair and recheck the affected pages only.
- **Stage order**:
  1. **Visual Construction Phase**: generate all SVG pages sequentially for visual consistency. Use layout judgment for chart marks during the draft. **MUST embed plot-area markers** per §3.1 below on every chart page — coordinate calibration is a post-generation step (see [`workflows/verify-charts.md`](../workflows/verify-charts.md)) that depends on these markers.
  2. **Quality Check Gate**: run `python3 scripts/svg_quality_checker.py <project_path>` on `svg_output/`. Any reported `error` MUST be fixed on the offending page before proceeding — repair and re-check the changed page. Keep lock values and required content intact. A non-PPT-safe exported font is reported as a `warning`; investigate it when the target system's missing font would cause a serious readability or export problem. Leave other `warning`s unchanged unless there is clear evidence of serious harm to readability, content integrity, or export usability. Do NOT repeat checks solely to clear warnings or defer checking until after `finalize_svg.py`.
  3. **Logic Construction Phase**: after SVGs pass the quality check, batch-generate speaker notes for narrative continuity.

### 3.1 Chart Plot-Area Marker (MANDATORY on every chart page)

> The [`verify-charts`](../workflows/verify-charts.md) workflow enumerates chart pages from `design_spec.md §VII`, then reads each page's plot-area marker to feed `svg_position_calculator.py`. Missing marker → verify-charts has to re-derive the plot area from axis lines, paying the cost on every run.

**Hard rule**: every SVG page that contains a data visualization chart includes a plot-area marker inside `<g id="chartArea">`, placed **after axis lines** and **before the first data element** (bar, line, area, point).

**Rectangular plot area** (bar / horizontal_bar / grouped_bar / stacked_bar / line / area / stacked_area / scatter / waterfall / pareto / butterfly):

```xml
<!-- chart-plot-area: x_min,y_min,x_max,y_max -->
```

**Radial charts** (pie / donut / radar):

```xml
<!-- chart-plot-area: pie | center: cx,cy | radius: r -->
<!-- chart-plot-area: donut | center: cx,cy | outer-radius: r1 | inner-radius: r2 -->
<!-- chart-plot-area: radar | center: cx,cy | radius: r -->
```

**How to determine coordinate values**:

| Value | Derivation |
|-------|------------|
| `x_min` | X coordinate of the Y-axis line (leftmost data boundary) |
| `y_min` | Y coordinate of the topmost grid line (highest data boundary) |
| `x_max` | X coordinate of the rightmost axis endpoint or grid line |
| `y_max` | Y coordinate of the X-axis baseline |
| `cx, cy` | Center point of pie/donut/radar (accounting for `transform="translate()"`) |
| `r` | Outer radius of the chart |

**Per-page verification** — after writing each chart SVG, confirm the marker exists:

```bash
grep "chart-plot-area" <project_path>/svg_output/<current_page>.svg
```

> All chart templates in `templates/charts/` include this marker as a reference. If you are drawing a chart and the marker is absent, you have a bug.
- **Technical specs**: see [shared-standards.md](shared-standards.md) for SVG/PPT constraints
- **Card containers**: use the patterns in §3.2 below; apply project colors and the locked page layout.
- **Reference — prefer semantic shapes over preset stacks (not a constraint)**: when a slide needs to express "ascending / converging / breaking through / stacking" — i.e., a relationship that goes beyond a generic arrow — prefer a single custom `<polygon>` or `<path>` that encodes the semantics geometrically, rather than stacking multiple preset arrows. A converging-tip path or a podium polygon reads faster than three arrows pointing at a label. Examples of this technique appear in many imported corporate decks; see `projects/01_template_import/svg_output/slide_01.svg` shape-158 for a reference (gradient-filled inward-pointing arrow). Do not codify these as templates — they are page-specific; the rule is just "consider polygon before stacking presets."
- **Reference — visual depth through restraint (not a constraint)**: layered depth comes from rhythm (flat vs lifted, dense vs spacious), not from shadows everywhere. Shadow typically suits 2-3 genuinely floating elements per page (cards on photos, primary CTA, overlays); keep peer-grid cards, dividers, body containers flat. Reach for typography weight, spacing, accent bars, subtle tints **before** shadow. Full rules in shared-standards.md §6.

### 3.2 Card Container Patterns

**Trigger**: use these patterns when the locked layout calls for cards; do not turn every page into a card grid. All sample coordinates and colors must be adapted to `spec_lock.md`.

| Pattern | Implementation |
|---|---|
| Half-rounded section tab | Draw one closed path with only its top two corners rounded (card header), or only its bottom two corners rounded (hanging tab). Never cover a full-rounded rectangle with another rectangle to fake square corners |
| Nested card border | Use an outer pale rounded rectangle and a smaller inner content rectangle; leave an 8-20 px band and reduce the inner corner radius. With a section tab, the outer layer also forms its backplate. Choose one container treatment: nested border, stroke, or shadow |
| Card grid | Four equal aspects: 2x2; three aspects: 1x3; six capability points: 2x3; four compact KPIs: 1x4. Preserve equal gutters and fit the actual canvas. Never use a card grid on `breathing` pages |
| Diagonal dashed connector | One `<line>` with its own `marker-end`, `orient="auto"`, and a dashed preset from shared-standards.md §7. Add a midpoint label (text or capsule) explaining the cross-quadrant relationship |
| Ground-anchor ellipse | Draw a flat, low-opacity ellipse before the floating icon/avatar/badge, about 10-15 px below its bottom. Use `rx` about 0.85 times the object's radius; `ry` 3-9 px and opacity 0.08-0.15 according to size. Keep `ry/rx <= 0.25`; do not combine with a filter shadow |
| Bidirectional interaction arrows | Use two parallel lines pointing in opposite directions; each has its own action label and matching arrowhead color. Distinguish initiator/responder using locked semantic colors; use one neutral color for peer collaboration |

**Half-rounded tab examples**: both use a 240x50 box at `(245, 140)`, radius 25. Keep the tab a single editable shape.

```xml
<!-- Rounded top, square bottom -->
<path d="M 270 140 h 190 a 25 25 0 0 1 25 25 v 25 h -240 v -25 a 25 25 0 0 1 25 -25 Z" fill="#2563EB"/>
<!-- Square top, rounded bottom -->
<path d="M 245 140 h 240 v 25 a 25 25 0 0 1 -25 25 h -190 a 25 25 0 0 1 -25 -25 Z" fill="#2563EB"/>
```

**Grid sizing**: for available width `W`, height `H`, `c` columns, `r` rows, and gutter `g`, use card width `(W-(c-1)*g)/c` and height `(H-(r-1)*g)/r`. Reserve the page header/footer before calculating; scale to the locked canvas rather than copying fixed 16:9 coordinates.

**Reference SVGs**: half-rounded tabs / nested borders: [`labeled_card.svg`](../templates/charts/labeled_card.svg); grids: [`quadrant_text_bullets.svg`](../templates/charts/quadrant_text_bullets.svg), [`kpi_cards.svg`](../templates/charts/kpi_cards.svg), [`icon_grid.svg`](../templates/charts/icon_grid.svg), [`comparison_columns.svg`](../templates/charts/comparison_columns.svg), [`vertical_pillars.svg`](../templates/charts/vertical_pillars.svg); diagonal connectors: [`matrix_2x2.svg`](../templates/charts/matrix_2x2.svg); ground ellipses: [`team_roster.svg`](../templates/charts/team_roster.svg); paired arrows: [`client_server_flow.svg`](../templates/charts/client_server_flow.svg). Read only a template selected for the current page.

### SVG File Naming Convention

Format: `<NN>_<page_name>.svg` (two-digit number from 01; name matches the deck's language and the page title in the Design Spec).

Examples: `01_封面.svg` / `02_目录.svg` / `03_核心优势.svg`; `01_cover.svg` / `02_agenda.svg` / `03_key_benefits.svg`.

---

## 4. Icon Usage

Planning chooses the library and inventory; SVG generation only implements. Use the project spec and lock plus the icon summary in [`design_spec_reference.md §VI`](../templates/design_spec_reference.md#vi-icon-usage-specification) when already loaded; no separate icon README read is required. This section defines placeholder syntax.

**Built-in icons — Placeholder method (recommended)**:

```xml
<!-- chunk-filled (straight-line geometry, sharp corners, structured) -->
<use data-icon="chunk-filled/home" x="100" y="200" width="48" height="48" fill="#005587"/>

<!-- tabler-filled (bezier-curve forms, smooth & rounded contours) -->
<use data-icon="tabler-filled/home" x="100" y="200" width="48" height="48" fill="#005587"/>

<!-- tabler-outline (light, line-art style — screen-only decks) -->
<use data-icon="tabler-outline/home" x="100" y="200" width="48" height="48" fill="#005587"/>

<!-- phosphor-duotone (single color + 20% backplate — soft depth without solid weight) -->
<use data-icon="phosphor-duotone/house" x="100" y="200" width="48" height="48" fill="#005587"/>

<!-- simple-icons (brand logos — used alongside the deck's primary library, only for real company/product marks) -->
<use data-icon="simple-icons/github" x="100" y="200" width="48" height="48" fill="#181717"/>

<!-- tabler-outline with thin / bold stroke (stroke-style libraries only) -->
<use data-icon="tabler-outline/home" x="100" y="200" width="48" height="48" fill="#005587" stroke-width="1.5"/>
<use data-icon="tabler-outline/home" x="100" y="200" width="48" height="48" fill="#005587" stroke-width="3"/>
```

> ⚠️ **Color**: ALWAYS use `fill="#HEX"` on `<use data-icon="...">`. NEVER use `stroke` or `fill="none"`, even for stroke-style libraries.
>
> **stroke-width** (stroke-style libraries only, currently `tabler-outline`): allowed values `{1.5, 2, 3}`. All placeholders MUST use `spec_lock.md icons.stroke_width` deck-wide. If missing, complete the lock from the resolved icon plan before using stroke icons. Ignored on non-stroke libraries.
>
> Icons are auto-embedded by `finalize_svg.py` — no need to run `embed_icons.py` manually.

**Searching for icons** — use terminal, zero token cost:
```bash
ls skills/ai-slides/templates/icons/chunk-filled/ | grep home
ls skills/ai-slides/templates/icons/tabler-filled/ | grep home
ls skills/ai-slides/templates/icons/tabler-outline/ | grep chart
ls skills/ai-slides/templates/icons/phosphor-duotone/ | grep house
ls skills/ai-slides/templates/icons/simple-icons/ | grep github
```

**Abstract concept → icon name** (names for `chunk-filled`; tabler libraries use their own equivalents — verify with `ls | grep`):

| Concept | chunk-filled | tabler-filled / tabler-outline |
|---------|-------|-------------------------------|
| Growth / Increase | `arrow-trend-up` | same |
| Decline / Decrease | `arrow-trend-down` | same |
| Success / Complete | `circle-checkmark` | `circle-check` |
| Warning / Risk | `triangle-exclamation` | `alert-triangle` |
| Innovation / Idea | `lightbulb` | `bulb` |
| Strategy / Goal | `target` | same |
| Efficiency / Speed | `bolt` | same |
| Collaboration / Team | `users` | same |
| Settings / Config | `cog` | `settings` |
| Security / Trust | `shield` | same |
| Money / Finance | `dollar` | `currency-dollar` |
| Time / Deadline | `clock` | same |
| Location / Region | `map-pin` | same |
| Communication | `comment` | `message` |
| Analysis / Data | `chart-bar` | same |
| Process / Flow | `arrows-rotate-clockwise` | `refresh` |
| Global / World | `globe` | `world` |
| Excellence / Award | `star` | same |
| Expand / Scale | `maximize` | same |
| Problem / Issue | `bug` | same |

> For self-evident names (home, user, file, search, arrow, etc.) — just `grep chunk-filled/` directly without consulting the table.

> ⚠️ **Icon validation**: use only the approved inventory whose filenames were verified during planning. Reuse that verification; check an actual filename only for a newly required icon or a concrete missing-file error, then synchronize the inventory before using it. Mixing libraries within one deck is FORBIDDEN except the declared brand-logo library.

---

## 5. Visualization Reference

Chart SVGs referenced in **VII. Visualization Reference List** are loaded once via the §1.0 batch read. This section governs adaptation only.

**Hard rule**: adapt the loaded chart SVG; do not improvise from memory and do not replicate verbatim. Apply project colors, typography, content; preserve visualization type.

**Adaptation rules**:
- **Preserve**: visualization type (bar/line/pie/timeline/process/framework…) as specified
- **Adapt**: data, labels, colors (project scheme), dimensions
- **Freely adjust**: composition, axis ranges, grid, legend, spacing, decoration — as long as the chart stays accurate and readable
- **Forbidden**: changing visualization type without spec justification; omitting data points or structural elements from the outline

> Templates: `templates/charts/` (70 types). Index: `templates/charts/charts_index.json`

### 5.1 Chart Coordinate Calibration

Coordinate calibration runs as a **standalone post-generation workflow**, not inside the executor pipeline. After SVG generation completes, if the deck contains data charts, run [`workflows/verify-charts.md`](../workflows/verify-charts.md) before post-processing.

The executor's only obligation here is upstream: embed the `<!-- chart-plot-area ... -->` marker on every chart page during initial draft (§3.1). Verify-charts enumerates chart pages from `design_spec.md §VII` (authoritative deck plan) and uses the marker to feed `svg_position_calculator.py`.

> Do NOT run `svg_position_calculator.py` during the initial draft. The calculator calibrates already-generated SVGs against their declared plot areas; running it before the SVG exists has nothing to compare against.

---

## 6. Image Handling

**Source of truth**: this section owns image status names and SVG embedding behavior. Use the Design Spec's Image Resource List: `Filename | Dimensions | Purpose | Type | Acquire Via | Status | Reference`. Analyze user images after the Design Confirmation and before writing the spec.

| Status | Source | Handling |
|--------|--------|----------|
| **Pending** | Acquisition required (`ai` / `web`) | Step 4 must resolve to `Generated`, `Sourced`, or `Needs-Manual`; none may remain when SVG generation starts |
| **Existing** | User-provided | Reference images directly from `../images/` directory |
| **Generated** | Generated by AI image generation | Reference images directly from `../images/` directory |
| **Sourced** | Web-acquired by Web image search | Reference from `../images/`; read `<project_path>/images/image_sources.json` for attribution (§6.1) |
| **Rendered** | Deterministic formula PNG | Reference from `../images/`; use `preserveAspectRatio="xMidYMid meet"` |
| **Needs-Manual** | Tool unavailable, or acquisition failed after one retry | Use dashed border placeholder unless the expected file has been supplied |
| **Placeholder** | Intentionally not prepared (`Acquire Via: placeholder`) | Use dashed border placeholder |

**Validation**: `Existing`, `Generated`, `Sourced`, and `Rendered` require an actual file at the expected path. Keep assets under project `images/` and external references in `svg_output/` during authoring; never mark an absent file ready.

```xml
<image href="../images/image.png" x="0" y="0" width="1280" height="720"
       preserveAspectRatio="xMidYMid slice"/>
```

**Mandatory**: declare `href`, `x`, `y`, `width`, and `height`. Prefer project-relative paths; absolute local paths are supported. Dimensions above are illustrative; use the locked canvas and image region.

| `preserveAspectRatio` | Behavior |
|---|---|
| `xMidYMid slice` | Center crop / cover; default for croppable images |
| `xMidYMid meet` | Show the complete image / contain; mandatory for no-crop assets |
| `none` | Stretch without preserving ratio; use only for intentional distortion |

**Preview (explicit request or concrete rendering failure only)**: serve the project root with `python3 -m http.server -d <project_path> 8000`, then open `http://localhost:8000/svg_output/<filename>.svg`. Direct local-file preview can block external images. Do not render or inspect page screenshots as a default generation step; follow SKILL.md's opt-in visual-review rule.

**Delivery**: `finalize_svg.py` embeds supported images as Base64 in `svg_final/`. Data URIs use `data:<MIME>;base64,...` (`image/png`, `image/jpeg`, `image/gif`, `image/webp`, `image/svg+xml`). Preserve Office EMF/WMF as external references for native PPTX embedding; do not rasterize them. Follow shared-standards.md §5: default native export reads `svg_output/`, legacy/preview export reads `svg_final/`; do not force a single source directory.

**Optimization**: match source resolution to the display region and compress oversized bitmaps before embedding; prefer JPEG for opaque photographs and PNG for transparency. Keep original source assets when producing optimized copies. Advanced embedding utilities: [`scripts/docs/image.md`](../scripts/docs/image.md#svg-image-embedding-utilities).

**Image clipping**: follow shared-standards.md §1.2 for `clipPath` on `<image>` only. If the desired crop cannot satisfy that contract, prepare a PNG with alpha before embedding.

**Placeholder**: Dashed border `<rect stroke-dasharray="8,4" .../>` + description text

**`no-crop` images**: when a `spec_lock.md images` entry ends with ` | no-crop`, size the container to the image's native ratio (from `analyze_images.py` or file dims) and use `preserveAspectRatio="xMidYMid meet"`. Untagged entries are croppable — default to `slice`.

**Formula images**: rows with `Acquire Via: formula` or `Type: Latex Formula` MUST be treated as no-crop even if a legacy `spec_lock.md` forgot the flag. Use the dimensions from `design_spec.md §VIII`, `image_analysis.csv`, or `images/formula_manifest.json`; do not normalize all formulas to one height unless the spec explicitly states that layout choice.

### 6.1 Inline Attribution for Sourced Images (web path)

Whenever the slide uses an image with `Status: Sourced`, look up the corresponding entry in `project/images/image_sources.json` and act on `license_tier`:

| `license_tier` | Action on this slide |
|---|---|
| `no-attribution` | Embed the `<image>` element only. **No credit element needed.** |
| `attribution-required` | Embed the `<image>` element plus a visible inline `<text>` credit using the layouts below |

**Mandatory**: write the credit in the SVG; post-processing and export do not add it.

| Layout | Placement and appearance |
|---|---|
| Single image | Bottom-right inside the image region, within about 8 px of its edge; 6–8 pt equivalent, scaled to the canvas (about 0.7–1% of its short edge). Use `#999999` on light backgrounds, or `fill="#FFFFFF" fill-opacity="0.6"` on dark backgrounds |
| Two or more images requiring credit | Combine credits into one page-bottom source line; use a/b/c image labels only when needed to identify each source |
| Hero / full-bleed | Put a roughly 1.5 cm bottom gradient band behind the credit: black stops with `stop-opacity` from `0` to `0.5`. Use about 7 pt white semi-transparent text, right-aligned about 24 px from the edge; scale placement to the canvas |

**Credit format**: `© {author} / {provider_short} / {license_short}`. Short provider names include `Openverse`, `Wikimedia`, `Pexels`, and `Pixabay`; retain the actual license and version, such as `CC BY 4.0`, `CC BY-SA 4.0`, or `Public Domain`. Drop empty fields. Multi-image example: `Sources: a, b © Jane Doe / Wikimedia (CC BY 4.0); c via Openverse (CC BY-SA 4.0)`.

**Source of truth**: keep the canonical manifest `attribution_text` unchanged; derive the compact visible credit from it. Drop full URLs, filenames, and the `License:` prefix; preserve author, provider, and license details. Example: `© Jane Doe / Wikimedia / CC BY-SA 4.0`; CC0 without an author may use `via Openverse / CC0`. If CC0/PD metadata is classified as `attribution-required`, still render the credit.

`svg_quality_checker.py` treats missing CC BY / CC BY-SA inline attribution as an **error**. Fix the offending SVG before post-processing.

**The manifest is the single source of truth for credits.** Do not duplicate license info into speaker notes or any other artifact.

---

## 7. Font Usage

Source of truth: `spec_lock.md typography`. Resolve role families per §2.1, preserving title/body/emphasis/code distinctions. LaTeX formulas that Planning rendered are PNG images, not a `code_family` text role.

If `spec_lock.md` is absent, complete Step 3 before drawing — do not invent a stack.

**Hard rule**: choose first Latin and first CJK families available on the intended PowerPoint target system, accounting for the converter's platform mappings. The Linux authoring host may use preview fallbacks; its font inventory does not determine whether the target PPTX font is valid. A safe trailing family does not rescue an unavailable leading typeface. Explicit custom-font choices require the Design Spec to record the install/embed requirement. Full rule: [`strategist.md`](./strategist.md) §g.

---

## 8. Speaker Notes Generation Framework

### Task 1. Generate Complete Speaker Notes Document

After all SVG pages are finalized, enter Logic Construction Phase and write the full notes to `notes/total.md`. Batch-writing (not per-page) lets transitions plan coherently.

**Pure spoken narration**: notes are read aloud verbatim by `notes_to_audio.py` (TTS). Write only what should be spoken. No visible markers, no labeled meta-lines, no enumerated key-point lists, no duration annotations — anything you write outside the heading will be vocalized.

**Per-page structure**: `# <SVG filename without .svg>` heading, pages separated by `---`. Write natural spoken prose carrying the page's core message and supporting facts; size it to the requested talk length rather than a fixed sentence count. Page-to-page transitions belong in the narration ("接下来……" / "Having framed X, let's turn to Y") — no bracketed `[过渡]` / `[Transition]` tags. Headings and separators are master-document structure, not spoken text.

**Default duration estimate**: use the requested talk length to size the master narration before writing it; roughly 220-260 Chinese characters per minute is a starting estimate, with room for pauses. Count `notes/total.md` once, excluding headings, or count only the split page files. Never sum both master and split notes. Do not inspect the splitting script to rediscover the documented heading format.

**Concrete examples** — same shape applies to any language; just write naturally in that language.

中文 deck：

```
# 02_市场格局

在明确了行业背景之后，我们来看具体的市场格局。当前线上零售集中度持续上升，前三大平台合计份额已经达到百分之六十八，腰部玩家正在被快速挤压，留给新进入者的窗口期不超过十八个月。这意味着我们的策略必须聚焦，而不是铺开。
```

英文 deck：

```
# 02_market_landscape

Having framed the industry backdrop, let's look at the actual market landscape. Online retail concentration keeps rising — the top three platforms now hold sixty-eight percent of combined share, mid-tier players are being squeezed fast, and the window for new entrants is under eighteen months. This means our strategy has to focus, not spread.
```

> 日本語 / 한국어 / 其他语言：照搬同样的结构，用对应语言自然书写即可。

**Number readability**: TTS reads digits and symbols literally. Prefer fully-spelled forms in the language being spoken when literal pronunciation would be awkward (e.g. Chinese "百分之六十八" reads better than "68%"; "1-2分钟" reads as "一减二分钟"). Plain integers and percentages in English are fine as-is.

**Common mistakes to avoid**:
- Leaving any bracketed stage marker (`[过渡]` / `[Transition]` / `[Pause]` / `[Data]` / `[Scan Room]` / `[Interactive]` / `[Benchmark]` etc.) in the text — they will be read aloud literally.
- Adding `要点：① …` / `Key points: (1) …` / `时长：2分钟` / `Duration: 2 minutes` / `Flex: …` lines — TTS will speak "要点 一 …".
- Mixing languages within one deck's notes.

### Task 2. Split Into Per-Page Note Files

Auto-split `notes/total.md` into per-page files in `notes/`.

**Naming**: match SVG names (`01_cover.svg` → `notes/01_cover.md`); `slide01.md` also supported (legacy).

---

## 9. Next Steps After Completion

**Auto-continuation**: after SVG checks, notes, applicable chart calibration, and any explicitly requested visual review, follow SKILL.md Step 6. Run note splitting, SVG finalization, and PPTX export separately in that order, then deliver. Export sources, options, and outputs are defined there; do not add another approval or review cycle.
