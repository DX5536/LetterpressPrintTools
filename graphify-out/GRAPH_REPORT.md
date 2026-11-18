# Graph Report - letterpress_src  (2026-11-19)

## Corpus Check
- 15 files · ~70,367 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 817 nodes · 2217 edges · 30 communities
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 103 edges (avg confidence: 0.81)
- Token cost: 665,447 input · 0 output

## Community Hubs (Navigation)
- Studio Home & Job Board
- Guillotine Assistant
- PaintMixer Mixing Engine
- Stouffer Calculator
- Impression & Shared Storage
- CardPress Scene & Materials
- Dielines Templates
- Studio Conventions & Rules
- Folio Products & Materials
- PlateGang Plates Mode
- Folio Files & Order Proof
- Merged Tools & Roadmap
- Holographic Foil & Detection
- Folio Camera & Light Compare
- Folio 3D Book Build
- PressQuote Costing & PDF
- PrintNest Order Panel
- PrintNest Layout Engine
- Graphify Workflow
- Folio Docs: Covers & Binding
- Folio Render Loop & Lights
- PrintNest PDF Placement
- Folio Imposition Export
- Impression Packing Calculator
- Check Artwork to Mixer Bridge
- CardPress Plate Pipeline
- PrintNest Colour Profiles
- Dielines Die PDF Rules
- PressQuote Quote Layout
- PrintNest Content Cut

## God Nodes (most connected - your core abstractions)
1. `CLAUDE.md: guidance for editing Letterpress Studio` - 81 edges
2. `README: Letterpress Studio front page` - 72 edges
3. `PaperGuillotineAssistant v3.2` - 71 edges
4. `Stouffer Calculator & Document v2.1` - 60 edges
5. `buildBook()` - 32 edges
6. `Folio` - 32 edges
7. `todo.md: Letterpress Studio tool ideas` - 27 edges
8. `prod()` - 26 edges
9. `PressQuote` - 26 edges
10. `rebuildLayout() (recompute sheets and refresh UI)` - 24 edges

## Surprising Connections (you probably didn't know these)
- `perSheet()` --semantically_similar_to--> `perSheet() (pieces per parent sheet)`  [INFERRED] [semantically similar]
  PaperStock_v1.html → PressQuote_v1.html
- `inkOnPaper() transparent ink film` --semantically_similar_to--> `kmMix() reflectance of mixture`  [INFERRED] [semantically similar]
  CardPress_v1.html → CMYK-PaintMixer_v6.html
- `CardPress v1 (3D letterpress card HTML app)` --conceptually_related_to--> `window.pmMix(hex, grams) bridge`  [AMBIGUOUS]
  CardPress_v1.html → CMYK-PaintMixer_v6.html
- `studio_restore storage event reload` --semantically_similar_to--> `studio_restore storage event reload`  [INFERRED] [semantically similar]
  CardPress_v1.html → CMYK-PaintMixer_v6.html
- `separate() per-ink alpha separation` --semantically_similar_to--> `inkFit() project pixel onto paper-to-ink line`  [INFERRED] [semantically similar]
  CardPress_v1.html → CMYK-PaintMixer_v6.html

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Quote to job to press feedback loop** — pressquote_v1_savequote, jobboard_v1_importquotes, impression_v1_openpq, pressquote_v1_settings_key [INFERRED 0.85]
- **Layout to cut-program planning pipeline** — paperguillotineassistant_v3_2_computeall, paperguillotineassistant_v3_2_makelayout, paperguillotineassistant_v3_2_axisfit, paperguillotineassistant_v3_2_bestprogram, paperguillotineassistant_v3_2_buildprogram, paperguillotineassistant_v3_2_bestplan, paperguillotineassistant_v3_2_plan1d, paperguillotineassistant_v3_2_axisedges [EXTRACTED 1.00]
- **Consumers of stepView step text** — paperguillotineassistant_v3_2_stepview, paperguillotineassistant_v3_2_renderprogram, paperguillotineassistant_v3_2_programtext, paperguillotineassistant_v3_2_renderrun, paperguillotineassistant_v3_2_buildprint, paperguillotineassistant_v3_2_pvshow [EXTRACTED 1.00]
- **Top-down machine view rendering** — paperguillotineassistant_v3_2_attachmv, paperguillotineassistant_v3_2_mvgeom, paperguillotineassistant_v3_2_buildmachinesvg, paperguillotineassistant_v3_2_animatemv, paperguillotineassistant_v3_2_thetaof, paperguillotineassistant_v3_2_mvcells [EXTRACTED 1.00]
- **Stouffer exposure correction flow** — stouffer_calculator_and_document_v2_1_ontimeinput, stouffer_calculator_and_document_v2_1_calculatecorrection, stouffer_calculator_and_document_v2_1_stepmultiplier, stouffer_calculator_and_document_v2_1_tweentime, stouffer_calculator_and_document_v2_1_useasnextexposure, stouffer_calculator_and_document_v2_1_renderuv [EXTRACTED 1.00]
- **Tools sharing PressQuote/JobBoard storage** — jobboard_v1_pending, impression_v1_pqread, impression_v1_jobslist, paperstock_v1, pressquote_v1_keys [EXTRACTED 1.00]
- **Cover logo/text mark rendering pipeline** — folio_v1_decalcanvas, folio_v1_trimalpha, folio_v1_decalmesh, folio_v1_reliefmaps, folio_v1_holooverlay, folio_v1_finishes [EXTRACTED 1.00]
- **3D book model build flow** — folio_v1_buildbook, folio_v1_covermats, folio_v1_boardgeo, folio_v1_papermat, folio_v1_sheetmeshes, folio_v1_addleaf, folio_v1_cornercaps [EXTRACTED 1.00]
- **Lighting preset application** — folio_v1_setlight, folio_v1_kelvin, folio_v1_envfor, folio_v1_syncholo, folio_v1_holo_uniforms [EXTRACTED 1.00]
- **Kubelka-Munk recipe solving pipeline** — cmyk_paintmixer_v6_inkoptics, cmyk_paintmixer_v6_kmmix, cmyk_paintmixer_v6_solvesubset, cmyk_paintmixer_v6_solverecipe, cmyk_paintmixer_v6_de00 [EXTRACTED 1.00]
- **Artwork check to ink mixer flow** — cmyk_paintmixer_v6_analyze, cmyk_paintmixer_v6_renderuse, cmyk_paintmixer_v6_inkgrams, cmyk_paintmixer_v6_pmmix, cmyk_paintmixer_v6_setrgb [EXTRACTED 1.00]
- **Shared plate masks feed 3D textures and plate PDF** — cardpress_v1_elements, cardpress_v1_masks, cardpress_v1_buildside, cardpress_v1_exportplates, cardpress_v1_renderpdf [EXTRACTED 1.00]
- **pdf-lib PDF export across studio tools** — printnest_v7_2_downloadpdf, printnest_v7_2_exportfilm, pressquote_v1_exportpdf, dielines_v1_exportpdf, pressquote_v1_pdf_export_pdflib [INFERRED 0.85]
- **Tabs reload on studio_restore backup** — printnest_v7_2_storage_listener, pressquote_v1_storage_listener, dielines_v1_storage_listener, pressquote_v1_studio_restore [EXTRACTED 1.00]
- **Plate pricing shared via pressquote_settings_v1** — pressquote_v1_settings_key, printnest_v7_2_pq_settings_read, printnest_v7_2_stats, pressquote_v1_cost [INFERRED 0.85]
- **Tools sharing PressQuote storage** — readme_pressquote, readme_jobboard, readme_paperstock, readme_impression, readme_key_pressquote_settings_v1, readme_key_pressquote_quotes_v1 [EXTRACTED 1.00]
- **Holographic foil after holospot in Folio and CardPress** — readme_holospot, claude_holographic_foil, claude_syncholo, readme_folio, readme_cardpress [EXTRACTED 1.00]
- **Merged tools as guest modes in shadow roots** — claude_merged_tools, claude_shadow_root_guest, todo_plategang, todo_preflight, readme_printnest_plates, readme_check_artwork [EXTRACTED 1.00]

## Communities (30 total, 0 thin omitted)

### Community 0 - "Studio Home & Job Board"
Cohesion: 0.07
Nodes (70): jobsList(), index.html (Letterpress Studio home), PREFIX storage-key-to-tool map, summary(), Job board (order kanban), importQuotes(), jobboard_jobs_v1 store, move() (+62 more)

### Community 1 - "Guillotine Assistant"
Cohesion: 0.07
Nodes (67): PaperGuillotineAssistant v3.2, animateMv(), applyMachine(), applySettings(), attachMv(), axisDef(), axisEdges(), axisFit() (+59 more)

### Community 2 - "PaintMixer Mixing Engine"
Cohesion: 0.07
Nodes (60): Additives (on top of colour weight), afterTarget(), analyze() preflight pixel analysis, applyData(), Check artwork guest (former Preflight, shadow DOM), checkPage() render + text/font scan, cmykToScreen() coated CMYK soft preview, Hue/saturation wheel picker (drawWheel, wheelPick) (+52 more)

### Community 3 - "Stouffer Calculator"
Cohesion: 0.08
Nodes (55): Stouffer Calculator & Document v2.1, Alibaba generic water-wash plate, applyData(), applyPlateTarget(), beep(), buildPrintReportHTML(), buildWedgeSVG(), calculateCorrection() (+47 more)

### Community 4 - "Impression & Shared Storage"
Cohesion: 0.10
Nodes (38): packingFor / caliperFrom / averages (pure, self-checks), plan1D cut program (self-check), STAGES + flags() (pure, self-checks), stepMultiplier (self-check), perSheet / level / packsToOrder / apply (pure, self-checks), Studio home keys 1-9 and 0 for tools 1-10; one-file backup, Tools table (Studio order, colour, dev notes), Download backup / Restore from file (merge + undo) (+30 more)

### Community 5 - "CardPress Scene & Materials"
Cohesion: 0.10
Nodes (43): Impression floor darkening (fake AO), applyTheme() / toggleTheme() (cardpress_theme), buildSide() colour/normal/roughness/displacement maps, changed() fast/full rebuild scheduling, clean() sanitize stored settings, draw() render, drawLine(), Edge painting / foil edge (+35 more)

### Community 6 - "Dielines Templates"
Cohesion: 0.13
Nodes (37): Dielines v1 (die-line template app), applyTheme() / toggleTheme(), T.band.build (belly band), T.bizcard.build, box(), T.card.build (folded card), T.coaster.build, COL (cut/score/perf/bleed/safe/glue colours) (+29 more)

### Community 7 - "Studio Conventions & Rules"
Cohesion: 0.10
Nodes (13): clean() validates stored records, cost() in PressQuote (unit x qty = net), CLAUDE.md: guidance for editing Letterpress Studio, Editing notes, Hard rules, studio_restore, OLD_STORE key migration (PaintMixer), Render generated PDFs with Python pymupdf (+5 more)

### Community 8 - "Folio Products & Materials"
Cohesion: 0.13
Nodes (30): BUILTIN offline cover fonts, Binding area / safety margin checks, Clear PVC sleeves, Leather inner vs outer surface, Procedural canvas textures, Ring binder (standard rings / large mechanism), C orbit camera state, coverMats() (+22 more)

### Community 9 - "PlateGang Plates Mode"
Cohesion: 0.16
Nodes (27): addFiles() (load PDF/PNG/JPG artwork via pdf.js), copySummary() (plate ganging summary to clipboard), DEF (PlateGang default settings), exportFilm() (Film PDF via pdf-lib, vectors kept), ON data-on dispatch map, pack() (try packing rules, keep fewest plates), packWith() (MaxRects packer with rule), window.PG (PlateGang plates mode module) (+19 more)

### Community 10 - "Folio Files & Order Proof"
Cohesion: 0.12
Nodes (26): addFiles(), afterPages(), buildTable(), Order & proof sheet / supplier request, centerLogo(), clearFiles(), clearLogo(), copySupplier() (+18 more)

### Community 11 - "Merged Tools & Roadmap"
Cohesion: 0.17
Nodes (24): CardPress (tool 4) shipped, CardPress: Google Fonts, send card to PressQuote, duplex coloured core, CardPress orbit view, R3-R13 corners, PDF import, edge paint/foil, Dielines (tool 8) shipped, todo.md: Letterpress Studio tool ideas, Done, Edge-painting & duplex preview (maybe a Folio product type), Folio: pages curve up near the spine (+16 more)

### Community 12 - "Holographic Foil & Detection"
Cohesion: 0.12
Nodes (25): Bleed & standard size detection, CIE 1931 wavelength-to-sRGB fit (Wyman, Sloan & Shirley 2013), Contrast stitching, Foil stamping (metallic, matt, clear, holographic), Holographic diffraction grating foil, holospot (Dmitry Kurash, MIT), Letterpress impression on paper, Height-field to normal map conversion (+17 more)

### Community 13 - "Folio Camera & Light Compare"
Cohesion: 0.14
Nodes (25): Side-by-side light comparison (split viewport), Page-turning leaf animation, camAuto(), camView(), centerX(), fitR(), flip back-view flip state, go() (+17 more)

### Community 14 - "Folio 3D Book Build"
Cohesion: 0.14
Nodes (23): addLeaf(), boardGeo(), buildBook(), buildClip(), buildFold(), Metal corner protectors, Falzarten (fold types: half, roll, zigzag, gate, parallel, cross), Spiral / Wire-O coil binding with pitch (+15 more)

### Community 15 - "PressQuote Costing & PDF"
Cohesion: 0.14
Nodes (23): PDF export via pdf-lib (bundled offline), autoJobName(), baseSideFor() (base render size by page count), clearAll(), Colour converters (syncColorFromRGB/CMYK/HSL, hslToRgb, onHexInput), Eyedropper (startPreviewPick, sampleFromPreview, pickFromScreen), handleFiles() (load dropped/picked files), loadImage() (96 dpi fallback) (+15 more)

### Community 16 - "PrintNest Order Panel"
Cohesion: 0.18
Nodes (20): buildChecks() (order warnings), copyOrderSummary() / copyNestCommand() / copyOrderSize(), copyText(), Cut/content-cut UI handlers and colour resolvers, fitMode() (direct / swapped / over limit), getLimits() / cmUp(), Keyboard shortcuts handler, layoutOptions() (+12 more)

### Community 17 - "PrintNest Layout Engine"
Cohesion: 0.20
Nodes (18): PrintNest v7.2 (sheet imposition app), applyPreset() / resetSettings(), autoCandidates() (every grid, smallest area first), Edge-fill UI handlers (onBlendChange, setBlendMode, refreshBlendUI), Boot sequence (syncUI, readSettings, loadSettings, rebuildLayout), computeAutoSheets() (split over sheets under size limit), LIMIT_PRESETS / onLimitPreset() / onLimitInput(), loadSettings() (+10 more)

### Community 18 - "Graphify Workflow"
Cohesion: 0.18
Nodes (15): graphify-out/.graphify_root and .graphify_python, pack() MaxRects plate packing (self-checks), pdf.js worker inlined as <script type=text/plain id=pdfWorkerSrc>, setNestMode (PrintNest mode switch, ?plates URL), Start-up prompt after a cleared chat, Claude Code, Credits, plategang_mode (+7 more)

### Community 19 - "Folio Docs: Covers & Binding"
Cohesion: 0.18
Nodes (15): boardGeo() rounded bevelled covers, COILS spiral binding (3:1/2:1 pitch), cornerCaps() metal corners, FOLDS panel tree + buildFold(), liveDecal logo sliders, need() shadow redraw (shadowMap.autoUpdate=false), normalTex() leather/linen/wood normal maps at mm scale, pressTex() page impression texture (+7 more)

### Community 20 - "Folio Render Loop & Lights"
Cohesion: 0.17
Nodes (16): Boot sequence, Colour temperature (Kelvin) lighting, PMREM environment reflections per light preset, draw() render loop, envFor(), fillUI(), FINISHES foil & print finishes table, Folio 3D menu & booklet preview (Letterpress Studio) (+8 more)

### Community 21 - "PrintNest PDF Placement"
Cohesion: 0.19
Nodes (16): blendOptions(), computeRotatedPlacement() (source /Rotate + fit turn), Unit constants (MM_TO_PT, PX_PER_MM, bitmap limits, SRC_BUDGET), contentInset() (artwork edge inset), Cutting lines, content cutline and crop marks, drawSheetToPDF() (one sheet as one PDF page), Edge fill from artwork (average/mirror/solid), sampleEdge() / edgeColors() (cached edge averages) (+8 more)

### Community 22 - "Folio Imposition Export"
Cohesion: 0.27
Nodes (12): busy(), Saddle-stitch imposition, download(), exportImposed(), exportOrder(), imposition(), loadPdf(), pdfSafe() (+4 more)

### Community 23 - "Impression Packing Calculator"
Cohesion: 0.29
Nodes (8): Impression (packing calculator & press log), averages(), calc() packing calculator, openPQ(), packingFor(), PQDEF PressQuote defaults, pqRead(), TYPE_HIGH 23.32 mm

### Community 24 - "Check Artwork to Mixer Bridge"
Cohesion: 0.36
Nodes (10): analyze() artwork check (pure, self-checks), inkGrams() (self-check), window.pmMix(hex, grams), setView (PaintMixer view switch, ?check URL), PaintMixer Check artwork view, Ink usage & cost table, cmyk_paintmixer_app2 / cmyk_paintmixer_theme / cmyk_pm_* (cmyk_pm_view), preflight_settings_v1 (+2 more)

### Community 25 - "CardPress Plate Pipeline"
Cohesion: 0.29
Nodes (9): buildSide (colour, normal, roughness, displacement, alpha), findInks / separate PDF ink separation (self-check), inkOnPaper() transparent ink = paper x ink (self-check), masks(side,k) one canvas per plate, PXMM_FAST / PXMM two-pass textures, CardPress, CardPress artwork PDF import (each ink colour becomes a plate), CardPress plate PDF (1:1 plate per ink/foil/impression, 1200 dpi) (+1 more)

### Community 26 - "PrintNest Colour Profiles"
Cohesion: 0.25
Nodes (9): attachOutputIntent() (/OutputIntents via pdf-lib), Colour profile chooser (ICC source/RGB/CMYK), copySourceOutputIntent() (keep source profile), detectICC() (scan PDF bytes for CMYK/RGB), downloadPDF() (sheet export PDF via pdf-lib), setExportBusy() / flashExportDone(), exportFileName() (German shop naming), PROFILES / SOURCE_CHOICES (output condition list) (+1 more)

### Community 27 - "Dielines Die PDF Rules"
Cohesion: 0.36
Nodes (8): Die PDF colours: cut magenta, score cyan dashed, T templates (build(p) returns cut/score/glue/labels mm), layout() feeds preview, PDF and SVG, offset() bleed/safe (self-check), Dielines outputs: design template PDF, die-maker PDF, layered SVG, Dielines, dielines_settings_v1 / dielines_theme, Dielines: sheet layout repeating one template for the die

### Community 28 - "PressQuote Quote Layout"
Cohesion: 0.36
Nodes (6): layQuote / jobLine (client quote layout), Bought-in supplier items (WIRmachenDRUCK, Alibaba), PressQuote job ticket PDF, Letterhead upload (PDF/PNG/JPG quote paper), PressQuote, PressQuote client quote PDF

### Community 29 - "PrintNest Content Cut"
Cohesion: 0.33
Nodes (6): autoContentCut() (bleed from file name), computeFixedLayout() (fill a fixed paper size), computeLayout(), gatherPageItems() (copies x qty x selected pages), PAPER (fixed sheet sizes A0-Tabloid), selectedPages() (page range parser)

## Ambiguous Edges - Review These
- `window.pmMix(hex, grams) bridge` → `CardPress v1 (3D letterpress card HTML app)`  [AMBIGUOUS]
  CardPress_v1.html · relation: conceptually_related_to
- `Folio` → `Edge-painting & duplex preview (maybe a Folio product type)`  [AMBIGUOUS]
  todo.md · relation: references

## Knowledge Gaps
- **2 isolated node(s):** `stock_items_v1 store`, `applyTheme() / toggleTheme() (cardpress_theme)`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 12 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Tools table (Studio order, colour, dev notes)` connect `Impression & Shared Storage` to `Studio Home & Job Board`, `PaintMixer Mixing Engine`, `CardPress Scene & Materials`, `Dielines Templates`, `Studio Conventions & Rules`, `Folio Products & Materials`, `PlateGang Plates Mode`, `Graphify Workflow`, `Folio Docs: Covers & Binding`, `Check Artwork to Mixer Bridge`, `CardPress Plate Pipeline`, `Dielines Die PDF Rules`, `PressQuote Quote Layout`?**
  _High betweenness centrality (0.502) - this node is a cross-community bridge._
- **What connects `stock_items_v1 store`, `applyTheme() / toggleTheme() (cardpress_theme)` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Studio Home & Job Board` be split into smaller, more focused modules?**
  _Cohesion score 0.06963470319634703 - nodes in this community are weakly interconnected._
- **Why does `index.html (Letterpress Studio home)` connect `Studio Home & Job Board` to `Guillotine Assistant`, `CardPress Scene & Materials`, `Dielines Templates`, `Impression Packing Calculator`?**
  _High betweenness centrality (0.192) - this node is a cross-community bridge._
- **Should `Guillotine Assistant` be split into smaller, more focused modules?**
  _Cohesion score 0.06720321931589537 - nodes in this community are weakly interconnected._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `window.pmMix(hex, grams) bridge` and `CardPress v1 (3D letterpress card HTML app)`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **What is the exact relationship between `Folio` and `Edge-painting & duplex preview (maybe a Folio product type)`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._