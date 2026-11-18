# Graph Report - letterpress_src  (2026-11-18)

## Corpus Check
- 15 files · ~74,370 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 557 nodes · 1280 edges · 15 communities
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 53 edges (avg confidence: 0.85)
- Token cost: 952,793 input · 0 output

## Community Hubs (Navigation)
- PrintNest (Sheets & Plates)
- PaintMixer & Artwork Check
- Guillotine Assistant
- Studio Docs & Rules
- Stouffer Exposure
- Quote-Job-Stock-Press Loop
- Folio Materials & Hologram
- CardPress & Dielines Export
- Folio File Loading
- Folio 3D Book & Folds
- Folio Order & Imposition
- Folio Cover Fonts
- Folio Camera & Steps
- Folio Checks & Proof
- Folio Settings State

## God Nodes (most connected - your core abstractions)
1. `Folio · Letterpress Studio (3D menu & booklet preview)` - 125 edges
2. `PrintNest v7.2 (Letterpress Studio)` - 90 edges
3. `CMYK PaintMixer v6` - 78 edges
4. `PaperGuillotineAssistant v3.2` - 72 edges
5. `Stouffer Calculator & Document v2.1` - 61 edges
6. `buildBook()` - 20 edges
7. `Letterpress Studio` - 20 edges
8. `PressQuote (job pricing & quotes)` - 19 edges
9. `exportOrder()` - 17 edges
10. `afterPages()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `buildSheet()` --semantically_similar_to--> `buildPrintReportHTML()`  [INFERRED] [semantically similar]
  CMYK-PaintMixer_v6.html → Stouffer_Calculator_and_Document_v2.1.html
- `init()` --implements--> `studio_restore storage-event reload`  [INFERRED]
  CMYK-PaintMixer_v6.html → Stouffer_Calculator_and_Document_v2.1.html
- `exportPlates()` --semantically_similar_to--> `exportPdf()`  [INFERRED] [semantically similar]
  CardPress_v1.html → Dielines_v1.html
- `perSheet()` --semantically_similar_to--> `perSheet()`  [INFERRED] [semantically similar]
  PaperStock_v1.html → PressQuote_v1.html
- `Check artwork view (former Preflight tool)` --conceptually_related_to--> `printWedge()`  [INFERRED]
  CMYK-PaintMixer_v6.html → Stouffer_Calculator_and_Document_v2.1.html

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **3D product model construction** — folio_v1_buildbook, folio_v1_buildfold, folio_v1_buildclip, folio_v1_covermats, folio_v1_papermat, folio_v1_decalmesh, folio_v1_stitchmesh, folio_v1_addleaf [EXTRACTED 1.00]
- **Printer preflight check pipeline** — folio_v1_runchecks, folio_v1_inkshare, folio_v1_zonesfor, folio_v1_sideof, folio_v1_drawproof, folio_v1_renderimposition [EXTRACTED 1.00]
- **Holographic foil method shared by Folio and CardPress** — claude_holographic_foil, claude_holospot, claude_folio, claude_cardpress, claude_syncholo [EXTRACTED 1.00]
- **Merged guest tools in shadow roots** — claude_merged_tools_pattern, claude_printnest_plates_mode, claude_paintmixer_check_artwork, claude_printnest, claude_paintmixer [EXTRACTED 1.00]
- **Artwork preflight pipeline** — cmyk_paintmixer_v6_openfile, cmyk_paintmixer_v6_checkall, cmyk_paintmixer_v6_checkpage, cmyk_paintmixer_v6_analyze, cmyk_paintmixer_v6_findings, cmyk_paintmixer_v6_show, cmyk_paintmixer_v6_renderuse [EXTRACTED 1.00]
- **Kubelka-Munk recipe match solver** — cmyk_paintmixer_v6_inkoptics, cmyk_paintmixer_v6_kmmix, cmyk_paintmixer_v6_mixlab, cmyk_paintmixer_v6_solvesubset, cmyk_paintmixer_v6_solverecipe, cmyk_paintmixer_v6_de00 [EXTRACTED 1.00]
- **Layout to cut-program planning pipeline** — paperguillotineassistant_v3_2_computeall, paperguillotineassistant_v3_2_makelayout, paperguillotineassistant_v3_2_axisfit, paperguillotineassistant_v3_2_bestprogram, paperguillotineassistant_v3_2_buildprogram, paperguillotineassistant_v3_2_bestplan, paperguillotineassistant_v3_2_plan1d, paperguillotineassistant_v3_2_axisedges [EXTRACTED 1.00]
- **Top-down machine view rendering** — paperguillotineassistant_v3_2_attachmv, paperguillotineassistant_v3_2_mvgeom, paperguillotineassistant_v3_2_buildmachinesvg, paperguillotineassistant_v3_2_animatemv, paperguillotineassistant_v3_2_thetaof, paperguillotineassistant_v3_2_mvcells [EXTRACTED 1.00]
- **Consumers of stepView step text** — paperguillotineassistant_v3_2_stepview, paperguillotineassistant_v3_2_renderprogram, paperguillotineassistant_v3_2_programtext, paperguillotineassistant_v3_2_renderrun, paperguillotineassistant_v3_2_buildprint, paperguillotineassistant_v3_2_pvshow [EXTRACTED 1.00]
- **Tools sharing PressQuote/JobBoard storage** — jobboard_v1_pending, impression_v1_pqread, impression_v1_jobslist, paperstock_v1, pressquote_v1_keys [EXTRACTED 1.00]
- **Tools sharing PressQuote storage** — claude_pressquote, claude_job_board, claude_impression, claude_paper_stock, claude_printnest_plates_mode [EXTRACTED 1.00]
- **Sheet layout engine pipeline** — printnest_v7_2_computelayout, printnest_v7_2_gatherpageitems, printnest_v7_2_layoutoptions, printnest_v7_2_computeautosheets, printnest_v7_2_autocandidates, printnest_v7_2_computefixedlayout, printnest_v7_2_fitmode [EXTRACTED 1.00]
- **PDF export flow** — printnest_v7_2_downloadpdf, printnest_v7_2_drawsheettopdf, printnest_v7_2_computerotatedplacement, printnest_v7_2_attachoutputintent, printnest_v7_2_copysourceoutputintent, printnest_v7_2_exportfilename [EXTRACTED 1.00]
- **Stouffer exposure correction flow** — stouffer_calculator_and_document_v2_1_ontimeinput, stouffer_calculator_and_document_v2_1_calculatecorrection, stouffer_calculator_and_document_v2_1_stepmultiplier, stouffer_calculator_and_document_v2_1_tweentime, stouffer_calculator_and_document_v2_1_useasnextexposure, stouffer_calculator_and_document_v2_1_renderuv [EXTRACTED 1.00]
- **Order and supplier output flow** — folio_v1_speclines, folio_v1_exportorder, folio_v1_suppliertext, folio_v1_copysupplier, folio_v1_mailsupplier, folio_v1_exportimposed [INFERRED 0.85]
- **Quote to job to press feedback loop** — pressquote_v1_savequote, jobboard_v1_importquotes, impression_v1_openpq, pressquote_v1_pressquote_settings [INFERRED 0.85]
- **Order panel / print-shop price check** — printnest_v7_2_updateorder, printnest_v7_2_orderentry, printnest_v7_2_buildchecks, printnest_v7_2_nestcommand, printnest_v7_2_ordersummarytext, printnest_v7_2_piecegroups [INFERRED 0.85]

## Communities (15 total, 0 thin omitted)

### Community 0 - "PrintNest (Sheets & Plates)"
Cohesion: 0.05
Nodes (84): PrintNest v7.2 (Letterpress Studio), applyPreset(), applySettings(), attachOutputIntent(), autoCandidates(), autoContentCut(), bestSource(), buildChecks() (+76 more)

### Community 1 - "PaintMixer & Artwork Check"
Cohesion: 0.06
Nodes (71): CMYK PaintMixer v6, afterTarget(), analyze() preflight pixel analysis, applyData(), buildSheet(), Check artwork view (former Preflight tool), checkAll(), checkPage() (+63 more)

### Community 2 - "Guillotine Assistant"
Cohesion: 0.07
Nodes (67): PaperGuillotineAssistant v3.2, animateMv(), applyMachine(), applySettings(), attachMv(), axisDef(), axisEdges(), axisFit() (+59 more)

### Community 3 - "Studio Docs & Rules"
Cohesion: 0.06
Nodes (49): analyze() artwork check, CardPress, cost() PressQuote pricing, Dielines, flags() job alerts, FOLDS / buildFold() fold types, Folio, Paper Guillotine Assistant (+41 more)

### Community 4 - "Stouffer Exposure"
Cohesion: 0.08
Nodes (55): Stouffer Calculator & Document v2.1, Alibaba generic water-wash plate, applyData(), applyPlateTarget(), beep(), buildPrintReportHTML(), buildWedgeSVG(), calculateCorrection() (+47 more)

### Community 5 - "Quote-Job-Stock-Press Loop"
Cohesion: 0.07
Nodes (41): Impression (packing calculator & press log), averages(), calc() packing calculator, jobsList(), openPQ(), packingFor(), PQDEF PressQuote defaults, pqRead() (+33 more)

### Community 6 - "Folio Materials & Hologram"
Cohesion: 0.12
Nodes (31): Folio · Letterpress Studio (3D menu & booklet preview), buildTable(), CIE 1931 multi-lobe fit (Wyman, Sloan & Shirley 2013), cornerInsert(), coverMats(), cropTex(), decalMesh(), envFor() (+23 more)

### Community 7 - "CardPress & Dielines Export"
Cohesion: 0.14
Nodes (19): CardPress (3D business card designer), buildSide(), exportPlates(), FOILS, holoMat(), inkOnPaper(), inkWarn(), PAPERS cotton stock catalogue (+11 more)

### Community 8 - "Folio File Loading"
Cohesion: 0.14
Nodes (21): addFiles(), Standard size + even bleed detection (0-6 mm), busy(), clearFiles(), clearLogo(), copySupplier(), detectSize(), geo finished size and bleed (+13 more)

### Community 9 - "Folio 3D Book & Folds"
Cohesion: 0.17
Nodes (18): addLeaf(), buildBook(), buildClip(), buildFold(), COILS binding wire presets, draw(), FOLDS Falzart definitions, go() (+10 more)

### Community 10 - "Folio Order & Imposition"
Cohesion: 0.18
Nodes (16): camAuto(), centerX(), download(), exportImposed(), exportOrder(), imposition(), Side-by-side two-light comparison via scissor viewports, Order & proof sheet PDF (+8 more)

### Community 11 - "Folio Cover Fonts"
Cohesion: 0.24
Nodes (11): BUILTIN offline fonts, decalCanvas(), fontCss(), gfLink(), GFONTS Google font list, isInstalled(), listLocalFonts(), loadFontList() (+3 more)

### Community 12 - "Folio Camera & Steps"
Cohesion: 0.39
Nodes (8): afterPages(), camView(), fitR(), goPage(), intro(), openStep(), renderThumbs(), tweenCam()

### Community 13 - "Folio Checks & Proof"
Cohesion: 0.43
Nodes (7): drawProof(), inkMemo pixel-scan cache, inkShare(), PRODUCTS catalogue, runChecks(), sideOf(), zonesFor()

### Community 14 - "Folio Settings State"
Cohesion: 0.32
Nodes (8): centerLogo(), orderSummary(), S settings state, save(), set(), localStorage settings persistence (folio_settings_v1) with studio_restore sync, specLines(), syncUI()

## Knowledge Gaps
- **13 isolated node(s):** `analyze() artwork check`, `inkGrams() ink usage`, `flags() job alerts`, `Letterpress Studio home (index.html)`, `FOILS` (+8 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 29 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Folio · Letterpress Studio (3D menu & booklet preview)` connect `Folio Materials & Hologram` to `Studio Docs & Rules`, `Folio File Loading`, `Folio 3D Book & Folds`, `Folio Order & Imposition`, `Folio Cover Fonts`, `Folio Camera & Steps`, `Folio Checks & Proof`, `Folio Settings State`?**
  _High betweenness centrality (0.392) - this node is a cross-community bridge._
- **What connects `analyze() artwork check`, `inkGrams() ink usage`, `flags() job alerts` to the rest of the system?**
  _13 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `PrintNest (Sheets & Plates)` be split into smaller, more focused modules?**
  _Cohesion score 0.05493133583021224 - nodes in this community are weakly interconnected._
- **Why does `Folio` connect `Studio Docs & Rules` to `Folio Materials & Hologram`?**
  _High betweenness centrality (0.360) - this node is a cross-community bridge._
- **Should `PaintMixer & Artwork Check` be split into smaller, more focused modules?**
  _Cohesion score 0.05860805860805861 - nodes in this community are weakly interconnected._
- **Should `Guillotine Assistant` be split into smaller, more focused modules?**
  _Cohesion score 0.06720321931589537 - nodes in this community are weakly interconnected._
- **Should `Studio Docs & Rules` be split into smaller, more focused modules?**
  _Cohesion score 0.05573770491803279 - nodes in this community are weakly interconnected._