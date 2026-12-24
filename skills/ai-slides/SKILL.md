---
name: ai-slides
description: >
  AI-driven multi-format SVG content generation system. Converts source documents
  (PDF/DOCX/URL/Markdown) into high-quality SVG pages and exports to PPTX through
  a staged workflow. Use when user asks to "create PPT", "make presentation",
  "生成PPT", "做PPT", "制作演示文稿", or mentions "ai-slides".
---

# AI Slides Skill

> AI-driven multi-format SVG content generation system. Converts source documents into high-quality SVG pages through a staged workflow and exports to PPTX.

**Core Pipeline**: `Source Document → Create Project → Planning → [Image Acquisition] → SVG generation → Quality Check → Post-processing → Export`

**Default execution path**: resolve design choices → write page briefs and lock → author/check P01 → author remaining pages continuously → check/repair the deck → write notes → calibrate data charts → post-process, export, and deliver. Do not add per-page checks, preview renders, image-recognition reviews, source exploration, or repeated design comparisons unless explicitly requested or needed to diagnose an observed failure.

**Failure scope**: an observed content, rendering, or export defect justifies diagnosis of the affected page or asset. A missing PPTX viewer, an anticipated overlap, or a harmless checker warning is not evidence of a defect and does not activate visual review. The standalone visual-review workflow still requires an explicit user request.

> [!CAUTION]
> ## 🚨 Global Execution Discipline (MANDATORY)
>
> **Mandatory across all steps:**
>
> 1. **STEP ORDER** — Verify each entry gate and execute steps in order. Do not bundle phases or prepare later-phase output early. Continue automatically through non-BLOCKING steps once their prerequisites are met.
> 2. **CONFIRMATION** — At an applicable ⛔ BLOCKING point, wait for an explicit user response. Prefer the host's permitted confirmation/input tool; otherwise ask in chat. Silence, timeout, empty results, and preselected options are not approval. Do not launch a separate confirmation UI.
>    **Prior authorization**: supplied choices or "use your recommendations; do not ask" resolve design choices within the request. Briefly state delegated decisions, record them in the spec/lock, and continue. This never overrides an explicit spec-review request or authorizes unrelated actions.
> 3. **SVG AUTHORING** — The main agent MUST directly write SVGs sequentially, one page at a time in one continuous context. No delegation, grouped page batches, or script-generated SVG batches, including loops or data-driven generators.
> 4. **EXECUTION LOCK** — Before each page, use the lock's colors, fonts, icons, images, `page_rhythm`, `page_layouts`, and `page_charts`; do not invent values. Reuse current-context content and read `<project_path>/spec_lock.md` only when relevant content is missing or incomplete, including after compression. Apply missing/empty-entry semantics from executor-base.md §2.1.

> [!IMPORTANT]
> ## 🌐 Language & Communication Rule
>
> - **Response language**: match the user's input and source materials. Explicit user override (e.g., "请用英文回答") takes precedence.
> - **Template format**: `design_spec.md` MUST follow its original English template structure (section headings, field names) regardless of conversation language. Content values may be in the user's language.

> [!IMPORTANT]
> ## 🔌 Compatibility With Generic Coding Skills
>
> - `ai-slides` is a repository-specific workflow, not a general application scaffold
> - Do NOT create `.worktrees/`, `tests/`, branch workflows, or generic engineering structure by default
> - On conflict with a generic coding skill, follow this skill unless the user explicitly says otherwise

## Main Pipeline Scripts

**Script usage**: execute documented commands directly when inputs are known. Use docs or `--help` for unresolved usage; read only relevant source sections for an actual failure, undocumented behavior, or requested code change. Do not preemptively inspect source, tour directories, or measure reference-file sizes.

| Script | Purpose |
|--------|---------|
| `${SKILL_DIR}/scripts/source_to_md/pdf_to_md.py` | PDF to Markdown |
| `${SKILL_DIR}/scripts/source_to_md/doc_to_md.py` | Documents to Markdown — native Python for DOCX/HTML/EPUB/IPYNB, pandoc fallback for legacy formats (.doc/.odt/.rtf/.tex/.rst/.org/.typ) |
| `${SKILL_DIR}/scripts/source_to_md/excel_to_md.py` | Excel workbooks to Markdown — supports .xlsx/.xlsm; legacy .xls should be resaved as .xlsx |
| `${SKILL_DIR}/scripts/source_to_md/ppt_to_md.py` | PowerPoint to Markdown |
| `${SKILL_DIR}/scripts/source_to_md/web_to_md.py` | Web page to Markdown (supports WeChat via `curl_cffi`) |
| `${SKILL_DIR}/scripts/project_manager.py` | Project init / validate / manage |
| `${SKILL_DIR}/scripts/analyze_images.py` | Image analysis |
| `${SKILL_DIR}/scripts/latex_render.py` | LaTeX formula rendering (manifest-driven PNG assets) |
| `${SKILL_DIR}/scripts/svg_quality_checker.py` | SVG quality check |
| `${SKILL_DIR}/scripts/total_md_split.py` | Speaker notes splitting |
| `${SKILL_DIR}/scripts/finalize_svg.py` | SVG post-processing (unified entry) |
| `${SKILL_DIR}/scripts/svg_to_pptx.py` | Export to PPTX |
| `${SKILL_DIR}/scripts/update_spec.py` | Propagate a `spec_lock.md` color / font_family change across all generated SVGs |

For complete tool documentation, see `${SKILL_DIR}/scripts/README.md`.

> **Windows note**: if a `python3 ...` command fails (common on python.org installs, which provide `python.exe` but not `python3.exe`), rerun the same command with `python` instead.

## Template Index

| Index | Path | Purpose |
|-------|------|---------|
| Layout templates | `${SKILL_DIR}/templates/layouts/layouts_index.json` | Query available page layout templates |
| Brand presets | `${SKILL_DIR}/templates/brands/brands_index.json` | Query available brand identity presets (color / typography / logo / voice) |
| Visualization templates | `${SKILL_DIR}/templates/charts/charts_index.json` | Query available visualization SVG templates (charts, infographics, diagrams, frameworks) |
| Icon library | `${SKILL_DIR}/templates/icons/` | Selection and usage rules are included in `templates/design_spec_reference.md §VI`; search filenames in the chosen library as needed |

---

## Workflow

### Step 1: Source Content Processing

🚧 **GATE**: User has provided source material (PDF / DOCX / EPUB / URL / Markdown file / text description / conversation content), or a topic to develop into presentation content.

#### 1.1 Topic-only Input

| Condition | Action |
|---|---|
| Familiar topic, such as introducing "Little Red Riding Hood" | Develop content directly from existing knowledge |
| No substantive source content and insufficient existing knowledge | Search and read relevant sources using built-in `web_search` / `fetch_url` tools or equivalents |

**Source priority**:

1. Wikipedia / Wikimedia
2. Official sites and institutional releases
3. Reliable news and academic papers

**Completion**: gather enough facts to cover the requested topic, retain source URLs with the collected content, and continue the main pipeline. No separate research confirmation, document/image package, or hand-off is required.

#### 1.2 File or URL Input

When the input source is a file or URL, process it according to its type:

| Input Source | Processing |
|---------------|---------|
| PDF file | `python3 ${SKILL_DIR}/scripts/source_to_md/pdf_to_md.py <file>` |
| DOCX / Word / Office document | `python3 ${SKILL_DIR}/scripts/source_to_md/doc_to_md.py <file>` |
| XLSX / XLSM / Excel workbook | `python3 ${SKILL_DIR}/scripts/source_to_md/excel_to_md.py <file>` |
| CSV / TSV | Read directly as plain-text table source |
| PPTX / PowerPoint deck | `python3 ${SKILL_DIR}/scripts/source_to_md/ppt_to_md.py <file>` |
| EPUB / HTML / LaTeX / RST / other | `python3 ${SKILL_DIR}/scripts/source_to_md/doc_to_md.py <file>` |
| Web link | `python3 ${SKILL_DIR}/scripts/source_to_md/web_to_md.py <URL>` |
| WeChat / high-security site | `python3 ${SKILL_DIR}/scripts/source_to_md/web_to_md.py <URL>` (requires `curl_cffi`, included in `requirements.txt`) |
| Markdown | Read directly |

> **Office vector assets (EMF/WMF) from DOCX/PPTX sources**:
> `doc_to_md.py` / `ppt_to_md.py` extract embedded Office vector images (.emf/.wmf)
> alongside bitmap images. After `import-sources`, these land in `images/`
> together with `image_manifest.json` and are first-class assets in §VIII Image Resource List.
>
> **Do NOT convert EMF/WMF to PNG.** The AI Slides pipeline preserves them as external
> references (`finalize_svg.py` skips them) and `svg_to_pptx.py` embeds them as
> PPTX-native media via `image/x-emf` / `image/x-wmf` MIME — PowerPoint renders them at full vector fidelity.
> Converting via LibreOffice/Inkscape introduces CJK font substitution drift and
> rasterization loss; the original EMF/WMF is always higher fidelity than the converted PNG.
>
> Browsers cannot render EMF (will show blank) — this is expected;
> the PPTX output is the source of truth.

**✅ Checkpoint — Confirm source content is ready, proceed to Step 2.**

---

### Step 2: Project Initialization

🚧 **GATE**: Step 1 complete; source content is ready (Markdown file, user-provided text, or requirements described in conversation are all valid).

Create the project and import available source files in one invocation:

| Situation | Action |
|-----------|--------|
| Has source files (PDF/MD/etc.) | `python3 ${SKILL_DIR}/scripts/project_manager.py init <project_name> --sources <source_files...> --move` |
| Topic or text in conversation only | `python3 ${SKILL_DIR}/scripts/project_manager.py init <project_name>`; use content already in context |

Initialization creates `<project_name>_<YYYYMMDD>` without choosing a canvas format. Resolve the canvas in Step 3 without asking for confirmation: use the user's explicitly requested format, otherwise default to 16:9 (`0 0 1280 720`). Record it in `design_spec.md` and `spec_lock.md`. Retain the returned `<project_path>` for subsequent steps.

Run initialization from the working root: its default parent is `<cwd>/projects`. If already inside the intended project parent, pass `--dir <absolute_parent_path>` rather than creating a nested `projects/` directory and moving it afterward. Use the returned path directly; other projects are not planning references unless the user supplied them.

> ⚠️ **MUST use `--move`** with `--sources` (not copy): all source files — Step 1's generated Markdown, original PDFs / MDs / images — are imported into the project during initialization. After execution they no longer exist at the original location. Intermediate artifacts (e.g., `_files/`) are handled automatically. If any source is skipped, initialization exits with an error and reports the created project path; resolve the import failure before continuing.

**✅ Checkpoint — Confirm project structure created successfully, `sources/` contains all source files, converted materials are ready. Proceed to Step 3.**

---

### Step 3: Planning Phase (MANDATORY — cannot be skipped)

🚧 **GATE**: Step 2 complete; project directory structure and source content are ready.

Read the planning guidelines; reuse them if already available in the current context:
```
Read references/strategist.md
```

> **Mandatory gate**: use the relevant sections of `templates/design_spec_reference.md` and retain its full I-XI output structure. Reuse content already in context. The AI rendering/palette catalogs are conditional on AI images; see the template read scope and `strategist.md` section 2.

**Canvas (no confirmation required)**: use the user's explicitly specified format; otherwise use 16:9 (`viewBox: 0 0 1280 720`). Record it in the design spec and execution lock without asking the user to choose or approve it.

**Design Confirmation** (full template: `templates/design_spec_reference.md`):

⛔ **BLOCKING for unresolved choices**: bundle the recommendations below and apply the global confirmation/prior-authorization rule. Once resolved, retain the decisions and proceed automatically; reopen only for a new requirement or concrete incompatibility.

**Read scope**: planning uses its guidelines and relevant design-spec/lock template sections. Read the chart catalog only when the outline calls for numeric or structural visualization. Read a selected mode/style file when needed to settle its behavior, then reuse it. Defer `executor-base.md`, `shared-standards.md`, and selected layout/chart SVGs until Step 5; do not preload generation references while still choosing the design.

**Next action**: for topic-only input with resolved design and no image/formula assets, write the page briefs and lock immediately. Do not insert font probes, generation-reference reads, source exploration, or coordinate planning before those files.

1. Page count range
2. Target audience
3. Style objective
4. Color scheme
5. Image usage approach

**Spec review**: only an explicit request activates [refine-spec](workflows/refine-spec.md): produce the full spec, then pause. Otherwise continue without offering a review.

**Automatic icon and typography planning (no confirmation required)**: choose icon usage, a consistent icon library when needed, font families, size hierarchy, and formula rendering from the topic, source content, audience, and selected visual style. Follow explicit user requirements first; record the choices in `design_spec.md` and `spec_lock.md` without presenting choices or requesting approval.

**Font target**: for normal editable PPTX delivery, use the documented Office-safe font stacks for the intended PowerPoint system. For example, `Arial, "Microsoft YaHei", sans-serif` is a documented starting stack for a Chinese business deck with no custom-font request. A Linux generation host need not have the target fonts installed; do not inspect its font inventory or converter fallback code just to select a default. Follow explicit custom-font/platform requirements; investigate an actual font failure or requested rendering-fidelity task when needed.

**Formula rendering policy (automatic)**:

| Policy | Behavior |
|---|---|
| `mixed` (default) | Planning renders complex formula-worthy expressions as PNG assets; simple inline expressions remain editable text / Unicode |
| `render-all` | Planning renders every formula-worthy expression as PNG assets |
| `text-only` | No formula rendering; formulas remain editable text / Unicode |

After the Design Confirmation is approved and **before finalizing Step 3**, if the selected formula policy is `mixed` or `render-all` and the content contains formula-worthy expressions, Planning MUST:

1. Identify explicit LaTeX and any source expressions that should be faithfully structured as formulas.
2. Write `<project_path>/images/formula_manifest.json` with only the formulas selected for rendering.
3. Run:
   ```bash
   python3 ${SKILL_DIR}/scripts/latex_render.py <project_path>
   ```
4. Include the rendered formula PNGs as `Acquire Via: formula`, `Status: Rendered`, `Type: Latex Formula` rows in `design_spec.md §VIII Image Resource List`; also list them in `spec_lock.md images` with `| no-crop`.

The formula renderer uses a provider fallback chain by default: `codecogs,quicklatex,mathpad,wikimedia`. The first three are color-aware; Wikimedia is an availability fallback. Formula PNGs are transparent by default: manifest `background` is the temporary render matte and transparency-removal reference, not a retained final background unless `transparent: false` is set for that item. Do not scan `spec_lock.md` for `$...$` or `$$...$$`. Dollar-delimited math in source material is only a signal for Planning; the renderer consumes the explicit manifest.

If the user provided images or formula PNGs were rendered, run analysis once **before finalizing Step 3**:
```bash
python3 ${SKILL_DIR}/scripts/analyze_images.py <project_path>/images
```

> ⚠️ **Image metadata**: use `analyze_images.py` and the resource list for dimensions and placement. The host image tool may inspect reference images and generated output as required by its own instructions.

**Authoring order**: follow `strategist.md` section 6.2: first write section IX's page outline and `spec_lock.md`; then perform applicable formula/image work and complete all I-XI sections with concise project-specific decisions. Keep both files synchronized using targeted edits. Do not repeatedly rewrite the full spec during SVG generation.

**Topic-only content**: when illustrative business figures are appropriate, mark them as examples, keep one small consistent set in section IX, and calculate all displayed totals, shares, and growth rates from that set once before SVG generation. Prefer qualitative results and actions where invented figures add no explanatory value. Do not invent a full financial model or benchmark dataset merely to fill pages.

**Output**:
- `<project_path>/design_spec.md` — human-readable design narrative
- `<project_path>/spec_lock.md` — machine-readable execution contract (skeleton: `templates/spec_lock_reference.md`); the agent uses its content from the current context and re-reads only when relevant content is missing

**✅ Checkpoint — Phase deliverables complete, auto-proceed to next step**:
```markdown
## ✅ Planning Phase Complete
- [x] Design choices resolved (specified, confirmed, or delegated by the user)
- [x] Spec review requested explicitly: follow refine-spec; otherwise continue automatically without a review offer
- [x] Design Specification & Content Outline generated
- [x] Execution lock (spec_lock.md) generated
- [ ] **Next**: Auto-proceed to [AI image generation / SVG generation] phase
```

---

### Step 4: Image Acquisition Phase (Conditional)

**GATE**: Step 3 is complete; the confirmed design spec and execution lock define the image resources. Formula assets are already rendered.

Run only when a resource row has `Acquire Via: ai` or `web`. Otherwise proceed to Step 5.

#### 4.1 Shared Preparation

Use the current project spec and lock for canvas, colors, rendering, palette, audience, and image rows. Reuse content already in context; ensure `<project_path>/images/` exists. Process `Pending` rows by their acquisition path; skip `user`, `formula`, and `placeholder` rows.

#### 4.2 AI Images - Built-in Tool

Call the host's built-in image-generation tool directly for each `ai` row. Follow the tool's documented arguments and reference-image handling. Do not use a generation script, provider API configuration, or an additional reference document.

**Prompt preparation**:

| Element | Rule |
|---|---|
| Deck identity | Use the rendering, palette behavior, and HEX values locked for the deck. Catalogs and custom rules are in the AI Image Catalogs appendix of `templates/design_spec_reference.md`; resulting project choices stay in `design_spec.md` section III |
| Preset details | Read only the selected rendering and palette leaf files if absent from context; custom dimensions use their locked behavior instead |
| Local image | Use the local-image type guide below; load only the selected type's detail file if absent from context. Treat the image as a self-contained region; do not reserve empty space for an SVG overlay inside it |
| Hero page | Describe a dominant object/person, typographic focal point, atmospheric backdrop, or custom composition directly. State subject count, placement, breathing space, and any calm area needed for SVG overlay; no type file is required |
| Subject | Expand the row's Reference intent into concrete subjects, relationships, and composition; use Purpose if Reference is empty |
| Domain accuracy | Consult source content for scientific or technical figures. Name relevant labels, units, scale, and diagram conventions; do not shorten away required detail |
| Text ownership | Keep body copy, page chrome, captions, and changeable data editable in SVG. `embedded` allows stable artwork text and figure-internal labels; name the exact characters. `none` requests no text, labels, or watermarks. Judge by editability, not language or assumed model limits |
| Color guidance | State that HEX codes, color names, and palette labels guide rendering and must not appear as visible text |
| People and brands | Follow the chosen rendering: stylized figures for illustration, editorial realism for photographic intent. Include real brand assets only when explicitly required by the resource row |
| Output | Request the intended aspect ratio, suitable resolution, and transparency when needed; save or copy the actual tool output to the row's exact `<project_path>/images/<filename>` |

**Local-image type guide**: a type defines the image's internal composition, not its page role, subject, or visual style. Select per image from Purpose and Reference; different images may use different types while sharing the deck's rendering and palette. A quadrant, loop, funnel, pyramid, and timeline are distinct structures, not interchangeable labels.

| Type / detail file | Composition and matching purpose | Example container sizes (px) |
|---|---|---|
| [infographic](references/image-type-templates/infographic.md) | 2–5 parallel zones; data summaries, metrics, step lists | 600×500 or 700×700 |
| [flowchart](references/image-type-templates/flowchart.md) | Sequential blocks with directional arrows; processes, workflows, pipelines | 1200×400 |
| [framework](references/image-type-templates/framework.md) | Central hub with satellites; methodology, models, system architecture | 700×700 |
| [matrix](references/image-type-templates/matrix.md) | 2×2 grid with perpendicular axes; SWOT, BCG, prioritization | 800×800 or 1280×720 |
| [cycle](references/image-type-templates/cycle.md) | Closed 3–6-step loop returning to its start; PDCA, flywheels | 700×700 or 800×800 |
| [funnel](references/image-type-templates/funnel.md) | Top-wide, bottom-narrow conversion stages; sales, marketing, hiring | 600×800 |
| [pyramid](references/image-type-templates/pyramid.md) | Bottom-wide, top-narrow hierarchy; needs, capabilities, value layers | 600×800 |
| [comparison](references/image-type-templates/comparison.md) | Symmetric A/B or before/after split; alternatives, pros/cons | 1200×500, or 600×500 per side |
| [timeline](references/image-type-templates/timeline.md) | Linear axis with milestones; history, evolution, roadmaps | 1200×350 |
| [map](references/image-type-templates/map.md) | Geographic outline with markers; offices, regions, supply chains | 1280×720 or 1200×500 |
| [scene](references/image-type-templates/scene.md) | Environment with narrative subjects; teams, lifestyle, stories, cases | 1200×720 or 800×600 |

Resource-list Dimensions take precedence over these example sizes. Otherwise derive a suitable container from the page layout and adapt to the tool's supported sizes. For `hero_page`, skip type selection and describe composition directly; use the confirmed slide canvas for a full-page image. Read each selected detail file at most once while it remains in context; its composition, text-policy variants, and prompt example supplement the locked rendering and palette.

Write a coherent visual description rather than a string of style tags. Reuse the deck's visual identity across images; when revising, change the failing dimension rather than replacing the entire style. Use a supported tool size or aspect ratio and account for differences in layout; never rename JPEG bytes to `.png` without conversion.

Mark the row `Generated` only after the actual file exists. Update the project resource list and execution lock with its final filename; run `analyze_images.py <project_path>/images` when dimensions are needed. No generation manifest or generated Markdown sidecar is required.

#### 4.3 Web Images

Only when `web` rows exist, read `references/image-searcher.md` and use `image_search.py` to search, download, and record provenance in `images/image_sources.json`. Reference is visual intent; translate it into search terms rather than treating it as a ready-made query.

Keep license/attribution metadata in `image_sources.json`. Render required credits on the relevant slide; do not put credits in speaker notes, SVG metadata, or a separate appendix.

#### 4.4 Verification and Failure Handling

After each successful acquisition, set `Generated` for AI or `Sourced` for web. Verify the file exists at the exact recorded path; do not claim success from a prompt or tool invocation alone.

On a recoverable acquisition failure, retry once with a targeted adjustment. If the tool is unavailable or the retry fails, mark the row `Needs-Manual`, report the reason and required filename, and continue other rows. For failed AI rows, include the prepared prompt in the handoff so the user can supply the missing file. Do not substitute a different acquisition path without user direction.

**Checkpoint**: every requested row is `Generated`, `Sourced`, or `Needs-Manual`; no `Pending` rows remain. Acquired files exist, and web rows have source records. Summarize missing files, then proceed to Step 5. Step 6 blocks export until required images exist.

---

### Step 5: SVG Generation Phase

🚧 **GATE**: Step 3 (and Step 4 if triggered) complete; all prerequisite deliverables are ready.

Read the execution references for this deck's locked `mode` + `visual_style` (from `spec_lock.md`):
```
Read references/executor-base.md                  # REQUIRED: common guidelines
Read references/shared-standards.md               # REQUIRED: sections 0-5; sections 6-7 only for effects actually used
Read references/modes/<locked-mode>.md            # narrative skeleton (spec_lock.md `mode`)
Read references/visual-styles/<locked-style>.md   # aesthetic (spec_lock.md `visual_style`)
```

> Read executor-base + shared-standards + the one locked mode file + the one locked visual-style file. For `mode: custom` or `visual_style: custom`, skip that preset file and follow `mode_behavior` / `visual_style_behavior` from `spec_lock.md` instead. Never glob `modes/` or `visual-styles/`.

**Pre-generation Batch Read (Mandatory)**: before the first SVG, batch-read every distinct layout SVG path referenced in `spec_lock.page_layouts` and every selected chart SVG in `spec_lock.page_charts` or §VII. Resolve skill-relative layout paths against `${SKILL_DIR}`; project/user paths are absolute. Reuse these references during generation; reread only when relevant content is missing or incomplete, including after compression, or a reference changes. See executor-base.md §1.0.

**spec_lock context availability (Mandatory)**: use the lock content already in the current context for colors / fonts / icons / images and the current page's `page_rhythm` / `page_layouts` / `page_charts`. Read `<project_path>/spec_lock.md` only when the relevant content is absent or incomplete, including after context compression. See executor-base.md §2.1.

> ⚠️ **Main-agent only**: SVG generation MUST stay in the current main agent — page design depends on full upstream context. Do NOT delegate to sub-agents.
> ⚠️ **Generation rhythm**: generate pages sequentially, one at a time, in the same continuous context. Do NOT batch (e.g., 5 per group).

**Visual Construction Phase**: generate SVG pages sequentially, one at a time, in one continuous pass → `<project_path>/svg_output/`

**First-page check (Mandatory)**: after writing P01, run `python3 ${SKILL_DIR}/scripts/svg_quality_checker.py <project_path>/svg_output/<first_page>.svg`. Fix errors before P02 and apply any general correction to later pages. This checks the authoring method, not the whole deck; final validation below remains required. Continue automatically after the check passes.

**Remaining pages**: write each complete SVG directly in one file operation, retaining upstream choices and applying the first-page corrections. Continue to the next page without running the checker, rendering a preview, measuring each line with converter helpers, or rewriting the spec between pages. Use conservative text fit and spacing from `executor-base.md` section 3. After all pages, fix concrete findings from the whole-deck check; recheck only changed pages until their errors are resolved. Leave harmless warnings unchanged.

**Quality Check Gate (Mandatory)** — after all SVGs, BEFORE speaker notes:
```bash
python3 ${SKILL_DIR}/scripts/svg_quality_checker.py <project_path>
```
- Any `error` (banned SVG features, viewBox mismatch, spec_lock drift, etc.) MUST be fixed before proceeding — return to Visual Construction, regenerate that page, re-run check.
- `warning` entries: leave unchanged and continue by default. Fix only when there is clear evidence of a serious impact on readability, content integrity, or export usability. Do not revise slides or repeat checks solely to clear warnings.
- Run against `svg_output/` (not after `finalize_svg.py` — finalize rewrites SVG and masks violations).

**Logic Construction Phase**: generate speaker notes → `<project_path>/notes/total.md`

Use `# <SVG filename without .svg>` for each page heading, followed by spoken prose; separate pages with `---`. No additional schema discovery or script read is needed. Write to the requested speaking duration in one pass: as a starting estimate, allow roughly 220-260 Chinese characters per minute, including pauses as appropriate. Estimate the master document once, excluding headings; do not add its length to the split files and count the same narration twice.

**✅ Checkpoint — Confirm all SVGs and notes are fully generated and quality-checked. Proceed directly to Step 6 post-processing**:
```markdown
## ✅ SVG Generation Phase Complete
- [x] All SVGs generated to svg_output/
- [x] svg_quality_checker.py passed (0 errors)
- [x] Speaker notes generated at notes/total.md
```

> **Chart pages?** If this deck contains data charts (bar / line / pie / radar / etc.), run the standalone [`verify-charts`](workflows/verify-charts.md) workflow before Step 6 to calibrate coordinates. AI models routinely introduce 10–50 px errors when mapping data to pixel positions; verify-charts eliminates that class of error. Skip if no chart pages.

> **Visual self-check (opt-in)?** If the user explicitly asked for a per-page visual re-pass on the SVGs ("跑一下视觉自检 / 视觉回看", "visual review", "check pages visually", etc.), run the standalone [`visual-review`](workflows/visual-review.md) workflow before Step 6. Do NOT run it by default and do NOT recommend it based on inferred model capability or deck size — trigger is user request only.

---

### Step 6: Post-processing & Export

🚧 **GATE**: Step 5 complete; all SVGs generated to `svg_output/`; speaker notes `notes/total.md` generated.

🚧 **Image readiness GATE** (when Step 4 left AI or web rows in `Needs-Manual`): every expected file must exist at `project/images/<filename>` before running 6.1. Intentionally agreed `placeholder` rows do not require an acquired file.

> If files are missing: PAUSE, list the missing filenames, provide the prepared prompts for failed AI rows and the required placement `project/images/<filename>`. Resume Step 6.1 only after all expected files are in place. `finalize_svg.py` and `svg_to_pptx.py` do not detect missing files at this layer — proceeding with gaps produces a deck with broken image references.

When missing assets are supplied, update their resource/lock entries, replace the temporary placeholders in affected SVGs, preserve required web-image credits, and check the changed pages before resuming export.

> ⚠️ Run the three sub-steps **one at a time** — each must complete successfully before the next.
> ❌ **NEVER** combine them into a single code block or shell invocation.

Canonical three-command pipeline:

**Step 6.1** — Split speaker notes:
```bash
python3 ${SKILL_DIR}/scripts/total_md_split.py <project_path>
```

**Step 6.2** — SVG post-processing (icon embedding / image crop & embed / text flattening / rounded rect to path):
```bash
python3 ${SKILL_DIR}/scripts/finalize_svg.py <project_path>
```

**Step 6.3** — Export PPTX (embeds speaker notes by default):
```bash
python3 ${SKILL_DIR}/scripts/svg_to_pptx.py <project_path>
```

| Output | Source | Behavior |
|---|---|---|
| `exports/<project_name>_<timestamp>.pptx` | `svg_output/` | Default native editable deck; preserves icons, image crops, and rounded shapes |
| `backup/<timestamp>/svg_output/` | `svg_output/` | Always saves frozen source SVGs for re-export |
| `exports/<project_name>_<timestamp>_svg.pptx` | `svg_final/` | Additional SVG-image preview only with `--svg-snapshot` |

**Completion**: after successful export, use the reported page count and output path, verify the file exists, and deliver it. Do not start another review/render cycle or rerun post-processing for optional polish. If a concrete content or export error is discovered, correct it and rerun only the necessary downstream steps.

**Paragraph editing**: mergeable dy-stacked paragraphs become one editable text frame with multiple `<a:p>` elements; mixed layouts retain per-line frames. Use `--no-merge` only for explicitly requested strict line fidelity or a layout that requires separate line frames.

**Optional animation flags** (the defaults already enable rich entrance animations — adjust only when the user asks for something different):
- `-t <effect>` — page transition. Default `fade`. Options: `fade` / `push` / `wipe` / `split` / `strips` / `cover` / `random` / `none`.
- `-a <effect>` — per-element entrance animation. Default `auto` (map effect from group id: chart→wipe, card-/step-/pillar-→fly, title/takeaway→fade; image-like ids `hero` / `figure-` / `image` / `img-` / `kpi` cycle a richer pool — zoom / dissolve / circle / box / diamond / wheel — so multiple images vary across the deck). Pass `none` to disable, a specific effect like `fade`, or `mixed` for the legacy 16-effect cycle. Requires top-level `<g id="...">` groups (already required by SVG generation).
- `--animation-trigger {on-click,with-previous,after-previous}` — Start mode (matches PowerPoint's animation-pane Start dropdown). Default `after-previous` (click-free cascade; pace via `--animation-stagger`). Use `on-click` for presenter-paced reveals, or `with-previous` for all-at-once.
- `--auto-advance <seconds>` — kiosk-style auto-play.

**Optional recorded narration** (only when the user asks for narrated/video export):

Follow [`generate-audio`](workflows/generate-audio.md): confirm backend, required voice, rate/settings, and embedding together once, then generate narration and optionally re-export with `--recorded-narration audio`. Do not invoke `notes_to_audio.py` outside that workflow.

Full effect list, anchor logic, and limits: [`references/animations.md`](references/animations.md).

> ❌ **NEVER** substitute `cp` for `finalize_svg.py` — finalize performs multiple critical processing steps
> ❌ **NEVER** force `-s output` for the legacy/preview pptx (PowerPoint's internal SVG parser drops icons and rounded corners). The default auto-split already gives native the high-fidelity source it needs without touching legacy.
> Use the default native PPTX export for normal delivery. Add `--svg-snapshot` only when a preview PPTX is requested; do not substitute a legacy image-only export for the required editable deck.




---

## Reference Resources

| Resource | Path |
|----------|------|
| Shared technical constraints | `references/shared-standards.md` |
| Canvas format specification | `references/canvas-formats.md` |
| Image-text layout patterns (Primary structures + Modifier layers — combine freely) | `references/image-layout-patterns.md` |
| Image layout sizing (math for side-by-side container dimensions) | `references/image-layout-spec.md` |
| SVG image embedding | `references/executor-base.md` §6 (included in SVG generation guidelines) |
| Icon library | `templates/icons/README.md` |

---

## Notes

- Local preview: `python3 -m http.server -d <project_path>/svg_final 8000`
- **Troubleshooting**: on generation issues (layout overflow, export errors, blank images, etc.), check `docs/faq.md` for known solutions
