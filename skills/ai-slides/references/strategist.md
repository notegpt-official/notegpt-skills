# Planning Guidelines

Run during SKILL.md Step 3 to settle design choices and produce a stable page outline, execution lock, and complete design spec.

## 1. Design Confirmation Process

**Mandatory**: apply SKILL.md's confirmation and prior-authorization rules to the choices below; bundle only unresolved choices.

**Hard rule**: retain supplied requirements and resolved choices across tool calls. Reopen a decision only for a new user requirement or concrete incompatibility; update the affected fields rather than redesigning the deck.

| Item | Action |
|---|---|
| a. Canvas | Use the requested format; otherwise 16:9, `viewBox: 0 0 1280 720`. No confirmation |
| b. Page count | Confirm a count/range unless supplied or delegated |
| c. Audience and scenario | Confirm the audience and presentation goal unless supplied or delegated |
| d. Style | Set narrative `mode` and aesthetic `visual_style`; use the catalogs in the lock template |
| e. Colors | Set a complete project palette; explicit user colors take precedence over brand/reference defaults, then topic recommendations |
| f. Icons | Select automatically; use one library, except real brand logos from `simple-icons` |
| g. Typography and formulas | Select automatically under section g below |
| h. Image approach | Set none, user-provided, AI, web, placeholders, or an explicitly requested combination |

### g. Typography and Formula Planning (Automatic)

**Mandatory**: use `design_spec_reference.md` section IV's font choices, stacks, and size ramp; copy exact per-role stacks into the lock. First Latin/CJK faces must be available on the intended PowerPoint target after platform mapping; trailing fallbacks do not rescue them. Record custom-font installation/embedding requirements. Prefer at most four families per stack and one macOS-exclusive fallback.

**Default - scale to canvas, then density (may adjust for viewing distance)**: choose body 18-24px at 720px canvas height, scaling proportionally for other heights. Apply the section IV role ratios; recompute when canvas size changes. A single-focus hero may use the cover-title band or a declared hero slot. Preserve this ramp in both deliverables. For ordinary editable PPTX delivery, use the documented Office-safe font stacks; a Linux preview host does not need those target fonts installed. Do not probe host fonts or inspect fallback implementation merely to choose a default stack. A requested preview/fidelity task or concrete font failure may require a targeted font check.

**When to run**: only formula-bearing content needs formula planning. Use the user's requested policy, otherwise `mixed`: render complex fractions, radicals, integrals, matrices, or multiline expressions; keep simple inline variables, percentages, and short expressions editable. `render-all` renders all formula-worthy expressions; `text-only` renders none. Faithfully structure source expressions; do not invent equations.

**Mandatory**: render selected formulas before finalizing Step 3, using SKILL.md's manifest and `latex_render.py` command. The manifest contains only selected source expressions; do not scan generated spec/lock files for math delimiters. The provider order is `codecogs,quicklatex,mathpad,wikimedia`; the default PNG is transparent. Use actual rendered metadata for image rows and `no-crop` lock entries. No formulas means no manifest, renderer, or formula-reference reads.

**Reference - manifest shape**: write `{"items":[{"id":"formula_001","latex":"E = mc^2","display":"block","color":"#1D1D1F","background":"#FFFFFF","transparent":true,"dpi":400,"filename":"formula_001.png"}]}` using actual source formulas and locked colors. The renderer writes dimensions, ratio, file, provider, and status back into the manifest.

### h. Image Planning (Conditional)

**When to run**: only when the agreed image approach uses assets. No-image decks skip the image catalogs, image-layout catalog, image analysis, and image acquisition.

| Approach | Planning action |
|---|---|
| User-provided | Reuse supplied assets; analyze dimensions once before finalizing Step 3 |
| AI | Select one deck-wide rendering and palette using the design template's AI Image Catalogs appendix and compatibility matrix; acquisition uses the host's built-in image tool |
| Web | Record concrete subjects and quality needs; Step 4 handles search, licensing, and attribution |
| Placeholder | Record intentionally deferred rows; do not start acquisition |

**Default - AI choice (may follow explicit user choices)**: when rendering/palette choices remain unresolved and the user has not delegated them, include at least three distinct compatible combinations in the bundled Design Confirmation. When choices are explicit or delegated, select one combination directly; skip alternative construction, comparison images, and hero approval pauses.

**Per-row intent**: record subject, purpose, and composition in section VIII. Keep rendering/style/HEX deck-wide; do not repeat them in each Reference. Choose image roles and layout patterns from the section VIII contract, including image-as-canvas coverage when applicable. Use actual dimensions for existing assets. Preserve no-crop treatment for formulas, charts, certificates, and other fidelity-sensitive assets.

---

## 2. Reference Read Scope

**Mandatory**: reuse references already in context. Read the design-spec template's common sections and the lock template once; use their existing catalogs rather than opening separate indexes. Keep all I-XI headings in the project spec, marking irrelevant sections as not applicable.

| Reference | Read condition |
|---|---|
| `../templates/design_spec_reference.md` I-II, III theme/colors, IV-VI, IX-XI | Common planning fields and rules |
| Same file, III AI Image Strategy / VIII / AI appendix | Only the relevant image/formula path; rendering/palette catalogs only for AI images |
| `../templates/spec_lock_reference.md` | Lock schema and mode/style selection catalogs |
| `modes/<selected>.md`, `visual-styles/<selected>.md` | Selected behavior only, if not already available |
| `../templates/charts/charts_index.json` | Once the page outline calls for data charts or structural visualization; section 3 |
| `image-layout-patterns.md` | Non-formula image rows only; exact patterns are required by section VIII |

**Forbidden - preloading**: do not load generation guidelines, shared SVG standards, unused mode/style leaves, or layout/chart SVGs during planning. Step 5 loads the selected generation references. Do not read script source or run exploratory commands when the documented command and inputs are already known.

---

## 3. Visualization Selection

**When to run**: when outline content calls for numeric or structural visualization. Read the chart catalog summaries once and match content shape against both Pick and Skip conditions. Translate source jargon into plain intent before matching. Structural pages include agendas, teams, processes, roadmaps, and frameworks; not every page needs a visualization.

**Per-page selection**: choose one fitting primary visualization, preferring a specific match over a generic one. Use actual catalog keys and paths; preserve the chosen visualization's core logic while adapting composition, colors, typography, and density. Record only selected references and their purpose in section VII and `page_charts`. Do not copy catalog summaries or generate rejected-candidate lists unless the user asks for a comparison or an unresolved choice actually requires one.

**Missing match**: use a faithful table or custom layout and mark `no-template-match` with a short reason. Do not force a misleading chart, invent a template key, or restart a full catalog review after a clear mismatch. Read selected SVG files in Step 5, not while deciding the outline.

---

## 4. Layout Planning

**Default - information weight (may follow explicit constraints)**: use section V's layout patterns as a vocabulary. Give each page a composition suited to its message rather than making every page a symmetric card grid. Adapt geometry to the chosen type sizes and content; do not change facts or remove required content to fit a template.

**Per-page rhythm**: declare `anchor`, `dense`, or `breathing` in the lock. Let narrative needs determine rhythm; an information-dense deck may be entirely `dense`. Breathing pages must convey an independent idea. Do not add empty dividers or filler endings to meet a quota.

**Per-page references**: declare `page_layouts` only for actual inherited layout SVGs; absence means free design. Declare `page_charts` only for real selected chart keys. Pair them on one page only when the layout is a compatible shell for that visualization.

---

## 5. Content Constraints

**Hard rule**: preserve user-authored titles, page order, required sections, and source facts. Mode shapes voice and organization within these constraints. Distinguish illustrative data from real results; do not invent achievements or equations.

**Per-block expression**: put usable content in section IX itself. Preserve narrative reasoning as full prose; use bullets or keywords for genuinely parallel items or data. Do not replace authored sentences with empty topic placeholders for later expansion.

**Per-page focus**: state one core message plus the title, content blocks, and selected visualization/layout intent. On a free-design cover, record a source-grounded hook and composition reference; imagery is optional. Add a closing takeaway/composition only when the ending has substantive content.

---

## 6. Workflow & Deliverables

### 6.1 Content Planning Strategy

**Mandatory**: draft the complete page list from the source and resolved requirements once. Preserve substantive source detail and the selected mode's voice. Give each page enough content to generate directly without rethinking the outline after reference reads.

**Default - topic-only examples**: use a small explicitly labeled example dataset only where useful; derive its displayed totals, ratios, and changes once. Reuse these exact values across page briefs, charts, and notes. Do not build unrelated synthetic financial detail, research fictional benchmarks, or revise the dataset independently on each page.

**Default - notes**: select presentation duration and a formal, conversational, or instructional delivery appropriate to the audience. Specify notes as spoken narration, not production instructions. Generate the master notes during Step 5 and split them in Step 6; use page headings only in the master, not in split note bodies.

### 6.2 Outline Output Specification

**Mandatory**: after design choices are resolved, use this order:

1. Write the concise page outline into `design_spec.md` section IX and write `spec_lock.md` before expanding design explanations or running conditional asset work. The draft spec may contain the remaining I-XI headings pending completion. Lock canvas, mode/style, palette, exact font stacks, body/ramp slots, icon inventory, page rhythm, and selected layout/chart references from the resolved choices.
2. Perform only applicable formula rendering and existing-image analysis from SKILL.md. Update the affected image rows, dimensions, and lock entries using actual results. AI/web rows stay Pending for Step 4.
3. Complete the same `design_spec.md` with project-specific choices under all I-XI headings. Use concise tables and short rationale; do not copy generic rules, catalogs, rejected alternatives, or long template examples into the project spec.
4. Check agreement between the outline and lock, including page count, exact color/font values, assets, rhythm, and selected references. Finalize Step 3 only when all required sections and applicable asset work are complete.

| Sections | Required project content |
|---|---|
| I-II | Identity, audience, scenario, page count, canvas, margins/content area |
| III-IV | Mode/style, complete palette, font roles/stacks and size ramp |
| V-VI | Layout/spacing principles and the actual icon library/inventory |
| VII-VIII | Selected visualization references and actual image resource rows, or not applicable |
| IX | Page titles, core messages, usable content blocks, layout/visualization intent |
| X-XI | Notes requirements and applicable SVG/PPT constraints |

**Hard rule**: keep both files synchronized. `spec_lock.md` is the execution contract; if a mismatch is discovered, reconcile the affected narrative field with it. Do not use divergence as permission to silently discard user requirements. Once both are complete, retain the choices and proceed. Make targeted edits for concrete corrections; do not repeatedly rewrite the entire spec as pages are generated.

**Default - concise planning**: record shared decisions in tables and each page's title, core message, actual content, and composition in a compact brief. Stop when generation inputs are complete; do not predesign every coordinate or narrate alternative outlines.

**When to run**: after SVG generation begins, use `scripts/update_spec.py` for `colors.*` or a deliberate global `typography.font_family` change. It replaces every font-family attribute and does not preserve per-role distinctions; do not use it for a single role. For per-role fonts, sizes, icons, images, canvas, or structural changes, update the affected lock/spec fields and re-author the affected SVG elements. Recheck changed pages and keep the narrative synchronized.

---

## 7. Project Folder

**Mandatory**: use the project path returned by SKILL.md Step 2. Do not initialize a second project or infer a format suffix. Save `design_spec.md`, `spec_lock.md`, and assets under that path.

---

## 8. Completion

**Mandatory**: follow SKILL.md's Step 3 checkpoint. If the user explicitly requested spec review, finish both deliverables and enter `refine-spec` before acquisition or SVG generation. Otherwise continue automatically to Step 4 for Pending AI/web rows, or Step 5 when no acquisition is needed. Do not add another approval or offer a review.
