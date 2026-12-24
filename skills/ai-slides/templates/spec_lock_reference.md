# Execution Lock

> **⚠️ Skeleton for Planning — do NOT copy verbatim into a project.** When producing `<project_path>/spec_lock.md`, emit only `##` sections with filled-in `-` data lines. Do NOT carry over any `>` blockquote guidance, HARD-rule notes, or override examples — those are author-time guidance, not runtime data. Every output line must be parseable data.
>
> Machine-readable execution contract. SVG generation uses relevant content already in the current context and re-reads this file only when that content is absent or incomplete. Values not listed here must NOT appear in SVGs. For design narrative (rationale, audience, style), see `design_spec.md`.
>
> After SVG generation begins, keep this lock, `design_spec.md`, and affected SVGs synchronized. Use `scripts/update_spec.py` only for `colors.*` or a deliberate deck-wide `typography.font_family` replacement. For per-role fonts, sizes, icons, images, canvas, or structure, edit the affected lock/spec fields and re-author the affected SVG elements; recheck changed pages before export.

## canvas
- viewBox: 0 0 1280 720
- format: PPT 16:9

> Planning: use the user's explicitly requested format; otherwise default to 16:9 (`0 0 1280 720`). Fill viewBox and format without asking for confirmation. Common values: `0 0 1280 720` (PPT 16:9), `0 0 1024 768` (PPT 4:3), `0 0 1242 1660` (Xiaohongshu), `0 0 1080 1080` (WeChat Moments), `0 0 1080 1920` (Story).

## mode
- mode: pyramid

> Planning: the deck's narrative skeleton, resolved under SKILL.md's confirmation and prior-authorization rules. One of `pyramid` / `narrative` / `instructional` / `showcase` / `briefing` — use the selection guidance below. SVG generation reads only the locked mode's file. Deck-wide. Or the literal `custom` for a bespoke direction no preset captures (a special cadence, a multi-mode fusion, a particular posture), whether requested or selected under delegated design choices. Then add a sibling `- mode_behavior:` paragraph (how the argument advances, title voice, page rhythm, register) that SVG generation follows in place of a preset file. One deck locks one value; don't default to `custom` when a preset fits. Writing a lock adds no separate confirmation step.

> **Mode selection (confirmation d, Layer 1)**: choose the narrative skeleton by the primary purpose of the body pages. Lock one mode deck-wide, independently of visual style; any mode can pair with any style. Record the rationale in `design_spec.md`.
>
> | Mode | Narrative skeleton | Best for |
> |---|---|---|
> | [`pyramid`](../references/modes/pyramid.md) | Conclusion first; MECE arguments; every datum carries a comparison | Decision support, analysis, strategy, board / exec reports |
> | [`narrative`](../references/modes/narrative.md) | Story arc — situation → tension → resolution; suspense and turns | Pitches, case studies, brand journeys, fundraising |
> | [`instructional`](../references/modes/instructional.md) | Concept decomposition; step-by-step; parallel exposition | Training, tutorials, explainers, knowledge sharing |
> | [`showcase`](../references/modes/showcase.md) | Visual-led impact; big imagery / numbers; emotional rhythm | Launches, brand reveals, event / promo decks |
> | [`briefing`](../references/modes/briefing.md) | Neutral, complete, scannable; topic titles, even weight, no thesis | Status updates, reference decks, catalogs, meeting packs, FAQs |
>
> **Close calls**: choose `pyramid` over `briefing` when a recommendation must land; choose `briefing` for complete, neutral reference. Choose `narrative` when tension and resolution carry the argument; `pyramid` when the conclusion comes first; `showcase` when visual presence leads. Choose `instructional` for step-by-step understanding, `briefing` for scan-friendly reference. A keynote-style request implies `showcase` pacing; choose its visual style separately.
>
> **User outline**: preserve the user's page order and titles. Apply mode to voice, register, and page-internal treatment; never reshape a supplied outline to fit a preset. With no supplied structure, let the mode organize the argument. Do not force mode variety.
>
> **Custom direction**: explain the bespoke cadence or fusion in plain language for the user's confirmation, then lock one `mode: custom` with one `mode_behavior` paragraph. Describe act sequence, posture shifts, title voice, page rhythm, and notes register. A dominant mode with occasional page-level variation does not require `custom`.
>
> **SVG generation**: read only `references/modes/<locked-mode>.md`; never glob the directory. For `custom`, use `mode_behavior` instead of a preset file.

## visual_style
- visual_style: swiss-minimal

> Planning: the deck's visual aesthetic, locked at confirmation `d` Layer 2. A preset name from the catalog below, **or** the literal `custom`. Reference intent (shape / decoration / whitespace / texture) — **not a whitelist**, and **carries no HEX** (color truth stays in `colors`). SVG generation reads only the locked style's file.
>
> **`custom`** — add a sibling `- visual_style_behavior:` row with a one-paragraph aesthetic description (shape language, decoration density, whitespace, typographic character, texture); no HEX, no color names. Tail-case, not a default.

> **Visual-style selection (confirmation d, Layer 2)**: choose one deck-wide aesthetic for shapes, decoration, whitespace, typography, texture, and elevation. Use the character and audience signals below; record the rationale in `design_spec.md`. The style is a reference, not a whitelist; pages may deviate with a reason.
>
> | Visual style | Character | Best for | Paired rendering |
> |---|---|---|---|
> | [`swiss-minimal`](../references/visual-styles/swiss-minimal.md) | Grid-locked, sharp, aggressive whitespace, no decoration | High-end consulting, architecture, type-led | `minimalist-swiss` |
> | [`soft-rounded`](../references/visual-styles/soft-rounded.md) | Rounded cards, gentle elevation, approachable | Product, SaaS, training, consumer | `flat` |
> | [`glassmorphism`](../references/visual-styles/glassmorphism.md) | Translucent glass panels, gradient light, floating depth | Modern SaaS, fintech, product launches, AI demos | `glassmorphism` |
> | [`dark-tech`](../references/visual-styles/dark-tech.md) | Dark canvas, glow accents, geometric precision | Tech, AI, data products, launches | `digital-dashboard` |
> | [`blueprint`](../references/visual-styles/blueprint.md) | Schematic line work on dark paper, isometric, annotated | Technical briefings, architecture, engineering | `blueprint` |
> | [`editorial`](../references/visual-styles/editorial.md) | Magazine hierarchy, rules & columns, serif/sans interplay | Finance, journalism, analysis, explainers | `editorial` |
> | [`photo-editorial`](../references/visual-styles/photo-editorial.md) | Full-bleed photography dominates, text points & captions | Architecture, design, fashion, culture, photo-led | `corporate-photo` |
> | [`data-journalism`](../references/visual-styles/data-journalism.md) | Multi-column micro-charts, sidebars, source lines, dense | Finance, market reviews, research, data reports | `editorial` |
> | [`brutalist`](../references/visual-styles/brutalist.md) | Newsprint density, ruled boxes, raw structure, flat | Annual reviews, research digests, manifestos | `screen-print` / `editorial` |
> | [`memphis`](../references/visual-styles/memphis.md) | Clashing color blocks, geometric confetti, bold outlines | Festivals, consumer, youth, launch hype | `flat` |
> | [`zine`](../references/visual-styles/zine.md) | Riso misregistration, halftone, limited palette, print grit | Culture, design talks, indie brands | `screen-print` |
> | [`vintage-poster`](../references/visual-styles/vintage-poster.md) | Mid-century flat blocks, halftone, retro-geometric warmth | Heritage, hospitality, cultural, anniversaries | `vintage-poster` |
> | [`paper-cut`](../references/visual-styles/paper-cut.md) | Layered cut-paper sheets, soft inter-layer shadow, tactile | Cultural / folk, children, festival, sustainability | `paper-cut` |
> | [`sketch-notes`](../references/visual-styles/sketch-notes.md) | Warm paper, doodle line work, soft pastel blocks | Education, training, onboarding, knowledge | `sketch-notes` |
> | [`ink-notes`](../references/visual-styles/ink-notes.md) | Pale field, black hand-ink, sparse semantic accent | Methodology, before/after, manifestos | `ink-notes` |
> | [`chalkboard`](../references/visual-styles/chalkboard.md) | Dark slate, chalk strokes, powdery pastel accents | Teaching, tutorials, classroom, academic | `chalkboard` |
> | [`ink-wash`](../references/visual-styles/ink-wash.md) | Rice-paper whitespace, brush marks, seal accent, still | Cultural, philosophy, heritage, 新中式 | `ink-notes` / `watercolor` |
> | [`pixel-art`](../references/visual-styles/pixel-art.md) | Strict pixel grid, blocky forms, limited palette, flat | Gaming, retro-tech, nostalgic, game-flavored | `pixel-art` |
>
> **Color ownership**: styles carry no HEX and lock no palette. Exact colors remain in `colors`; image palette/rendering catalogs are in `design_spec_reference.md` AI Image Catalogs appendix. When AI images are used, prefer the paired rendering for a shared aesthetic; override when content demands. Image-only renderings such as `nature`, `warm-scene`, and `fantasy-animation` can pair with any suitable layout style.
>
> **SVG generation**: read only `references/visual-styles/<locked-style>.md`; never glob the directory. For `custom`, follow `visual_style_behavior` instead of a preset file.

## colors
- bg: #FFFFFF
- primary: #......
- accent: #......
- secondary_accent: #......
- text: #......
- text_secondary: #......
- border: #......
- image_rendering: vector-illustration
- image_palette: cool-corporate

> Planning: fill only colors actually used. Add extra rows as needed; delete unused rows rather than leave as `#......`.
>
> **`image_rendering` and `image_palette`** — required only when `images` section below contains `ai`-sourced files. Use names from the rendering and palette catalogs in `templates/design_spec_reference.md` AI Image Catalogs appendix, or the literal string `custom`. AI image generation applies them deck-wide. Omit both rows when the deck has no AI-generated images.
>
> **`custom` escape hatch.** When set to `custom`, add a sibling `*_behavior` row carrying a one-paragraph prose description. AI image generation uses that prose instead of a preset snippet. Tail-case only; follow the [Custom Behavior Contract](design_spec_reference.md#custom-behavior-contract).
>
> ```
> - image_rendering: custom
> - image_rendering_behavior: "Hand-screened poster aesthetic — slightly misregistered halftone overlays, 3 flat ink colors with visible dot pattern at 12% opacity, no gradients, no anti-aliased edges; reads as silkscreen print."
> - image_palette: custom
> - image_palette_behavior: "Primary deep aubergine `#4C1D95` anchors ~35% of canvas; secondary warm cream `#FEF3C7` carries ~55% as breathing field; accent burnished gold `#D4AF37` in 5-10% as ceremonial accents. No fourth color."
> ```

## typography
- font_family: "Microsoft YaHei", Arial, sans-serif
- title_family: Georgia, SimSun, serif
- body_family: "Microsoft YaHei", "PingFang SC", Arial, sans-serif
- emphasis_family: Georgia, SimSun, serif
- code_family: Consolas, "Courier New", monospace
- body: 22
- title: 32
- subtitle: 24
- annotation: 14

> **All five family lines are listed explicitly** so Planning considers every role — `code_family` and `emphasis_family` are easily forgotten. In a real `spec_lock.md`:
> - Keep any `*_family` whose role genuinely differs from `font_family`.
> - **Omit** any `*_family` equal to `font_family` — SVG generation falls back to `font_family` for missing roles, so writing it twice is noise. (Exception: keep `code_family` even when equal — monospace is conceptually distinct.)
> - `code_family` applies to code snippets only. LaTeX formulas rendered by `latex_render.py` are PNG image assets and must be listed under `images`.
>
> `font_family` is the default fallback. Every declared family is a CSS font-stack string.
>
> **Source**: copy verbatim from the *Per-role font stacks* list in `design_spec.md §IV Font Plan`. Stack **order** encodes browser-rendering intent (Latin-led vs. CJK-led) that the breakdown table cannot — strings here must match character-for-character. See `design_spec.md §IV` for the explainer.
>
> Sizes (`body` / `title` / etc.) are in px, matching SVG units. `body` is the **required baseline anchor** — all other sizes derive as ratios of it (ramp table: `design_spec_reference.md §IV`).
>
> **Size slots are anchors, not a closed menu.** Common slots (`title` / `subtitle` / `annotation`) cover frequent cases. Add role-specific slots (e.g. `cover_title: 72`, `hero_number: 48`, `chart_annotation: 13`) when needed — common for cover-heavy decks, consulting-style hero numbers, dense pages. SVG generation may use intermediate sizes as long as the ratio to `body` sits in the role's ramp band.
>
> **⚠️ PPT-safe stack discipline (HARD rule).** PPTX stores concrete Latin/CJK typefaces with no CSS runtime fallback. Choose first Latin and first CJK families available on the intended PowerPoint target system after converter platform mapping, not necessarily on the Linux generation host. A safe trailing family does not rescue a missing leading face. Preserve explicit custom fonts only with the Design Spec's install/embed requirement.
>
> **Stack length discipline.** 3-4 fonts per stack is the sweet spot. Converter only writes the **first** Latin and **first** CJK font into PPTX — everything after is silently dropped. macOS-only families (`Songti SC`, `Menlo`, `Monaco`, `Helvetica`) are auto-mapped to Windows equivalents via `FONT_FALLBACK_WIN` (see `scripts/svg_to_pptx/drawingml_utils.py`); stacking both is redundant. Lead with Windows-preinstalled fonts (`Microsoft YaHei` / `SimSun` / `Arial` / `Georgia` / `Consolas`); keep at most **one** macOS-exclusive family (typically `"PingFang SC"`) as a browser-preview nicety.

## icons
- library: chunk-filled
- brand_library: simple-icons
- inventory: target, bolt, shield, users, chart-bar, lightbulb

> `library` MUST be exactly one of `chunk-filled` / `tabler-filled` / `tabler-outline` / `phosphor-duotone` — mixing is forbidden. `brand_library: simple-icons` is optional; include only when the deck uses real company / product brand marks, otherwise omit. `inventory` lists approved icon names (no library prefix); SVG generation may only use icons from this list.
>
> **`stroke_width` (stroke-style libraries only)** — required when `library` is stroke-based (currently `tabler-outline`); allowed values `1.5` / `2` / `3`. SVG generation MUST apply this value to every `<use data-icon="...">` placeholder via `stroke-width`, deck-wide. Omit for non-stroke libraries (`chunk-filled` / `tabler-filled` / `phosphor-duotone`) — ignored there. For heavier weight switch library; do not exceed `3` (at 24×24 strokes merge and the icon stops reading as line art).
>
> Example for stroke-style libraries:
> ```
> - library: tabler-outline
> - stroke_width: 2
> - inventory: home, chart-bar, users, bulb
> ```

## images
- cover_bg: images/cover_bg.jpg
- q3_revenue_chart: images/q3_revenue.png | no-crop
- formula_001: images/formula_001.png | no-crop

> One entry per image file used. Append ` | no-crop` only for images that must not lose pixels (data screenshots, charts, certificates, rendered LaTeX formulas) — SVG generation will size the container to native ratio and use `preserveAspectRatio="xMidYMid meet"`. Untagged entries default to croppable (`slice`). Remove the section entirely if no images.

## page_rhythm
- P01: anchor
- P02: dense
- P03: breathing
- P04: dense
- P05: dense
- P06: breathing
- P07: anchor

> One entry per page. Key: `P<NN>` (zero-padded, matching `§IX Content Outline` in `design_spec.md`). Value: one of the three rhythm tags. SVG generation reads per page and applies the tag's layout discipline — breaks the "every page looks the same" pattern.
>
> **Vocabulary** (exactly these three values):
> - `anchor` — Structural pages (cover / chapter opener / TOC / ending). Inherit a declared layout's structure and apply the project identity; otherwise use the page brief's free-design composition.
> - `dense` — Information-heavy pages (data, KPIs, comparisons, multi-point lists). Card grids, multi-column layouts, tables, charts all permitted.
> - `breathing` — Low-density pages (single concept, hero quote, big image + caption, section transition). Avoid **multi-card grid layouts** (multiple parallel rounded containers as the primary structure); organize via naked text, dividers, whitespace, or full-bleed imagery. Single rounded elements (hero image corners, callouts, tags, one emphasis block) are fine. Proportions follow information weight — not a preset ratio menu.
>
> **Rhythm follows narrative**: `breathing` pages appear where narrative genuinely pauses — section transitions, a single argument worth standalone emphasis, a deliberate stop after a dense sequence. A data briefing or consulting analysis may legitimately be nearly all `dense` — **do not invent filler pages** to pad rhythm. Validation: every `breathing` page must answer "what independent thing is this page saying?".
>
> **Missing or incomplete section** → complete it from the resolved page outline before generating affected pages. Do not invent a default rhythm during SVG generation.

## page_layouts
- P01: templates/layouts/academic_defense/01_cover.svg
- P03: templates/layouts/academic_defense/02_chapter.svg
- P04: templates/layouts/academic_defense/03_content.svg

> One entry per page **that inherits a layout SVG**. Key: `P<NN>` matching §IX. Value: the exact SVG path including `.svg`. Skill-library paths are relative to `${SKILL_DIR}` (as above); project-local or user-supplied layouts use absolute paths. Record the actual selected file in §IX too. No template copying or installation step is required merely to reference an existing SVG.
>
> **No entry for a page** → that page is free design (no template inheritance). Mixed decks are supported: e.g., cover/chapter pages inherit a template while content pages are free.
>
> **Hard rule**: Use both `page_layouts` and `page_charts` for the same page only when the layout template is a compatible shell for the chart. Do not assign a conflicting layout just to fill every page: a waterfall chart should not inherit a timeline layout, and KPI cards should not inherit a circle-diagram layout unless that is the intended visual structure. When no compatible layout exists, omit the page from `page_layouts`.
>
> **Whole section omitted** → entire deck is free design. Equivalent to no rows but cleaner; do this when zero pages reference a template.
>
> **Planning source**: copy the exact layout paths from `design_spec.md §IX Content Outline`. Resolve missing files before generation; do not silently replace a declared layout with free design or infer inheritance from directory contents.

## page_charts
- P05: bar_chart
- P09: timeline
- P12: quadrant_bubble_scatter

> One entry per page **that adapts a `templates/charts/` chart template**. Key: `P<NN>` matching §IX. Value: chart template basename without `.svg` (must match a key in `templates/charts/charts_index.json`).
>
> **No entry for a page** → no library chart template is assigned. The page may have no chart, or a custom chart recorded as `no-template-match` in `design_spec.md §VII`; consult §VII and §IX to distinguish them.
>
> **Whole section omitted** → no library chart templates are assigned. This does not imply that the deck has no charts. Every data-driven chart, including a custom chart, still requires coordinate calibration under `verify-charts`.
>
> **Planning source**: copy from `design_spec.md §VII Visualization Reference List` — only the rows whose `reference template path` points to a `templates/charts/` file. Pages marked `no-template-match` in §VII MUST NOT appear here.

## forbidden
- Mixing icon libraries
- rgba()
- `<style>`, `class`, `<foreignObject>`, `textPath`, `@font-face`, `<animate*>`, `<script>`, `<iframe>`, `<symbol>`+`<use>`
- `<g opacity>` (set opacity on each child element individually)
- HTML named entities in text (`&nbsp;`, `&mdash;`, `&copy;`, `&ndash;`, `&reg;`, `&hellip;`, `&bull;` …) — write as raw Unicode (`—`, `©`, `→`, NBSP, etc.); XML reserved chars `& < > " '` must be escaped as `&amp; &lt; &gt; &quot; &apos;`. See shared-standards.md §1.0
