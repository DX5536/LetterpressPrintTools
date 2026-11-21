# PROJECT.md

Guidance for Claude when working on this folder. `README.md` is the public front page (for users); this file is for whoever edits the code. `todo.md` holds the ideas for new tools.

## Continue from here (read this first after a cleared chat)

**Start-up prompt.** When the chat starts from zero, do this before touching code:
1. Read this file, then `todo.md` for what is open.
2. Check for the knowledge graph in `graphify-out/` (`graph.json`, `GRAPH_REPORT.md`, `graph.html`). If it exists, read `GRAPH_REPORT.md` (communities, most connected nodes, cross-tool links) and answer "where is X / what touches Y" with `graphify query "<question>"` (or `/graphify query`) before grepping the multi-MB HTML files. The interpreter graphify uses is saved in `graphify-out/.graphify_python`.
3. The graph can be stale: compare the date of `graphify-out/graph.json` with the tool files you will edit. If they are newer, or the graph is missing, rebuild it with `/graphify`. It is built from `.graphify_src/` (gitignored, `graphify-out/.graphify_root` points at it): each tool is mirrored there as `<tool>.js`, only its own inline scripts at their original line numbers (vendored three.js, pdf.js, pdf-lib dropped), plus the `.md` docs. Graphify parses the `.js` with tree-sitter for free, so only the three docs cost tokens (one small Haiku subagent). A node's `L<n>` is the line in the `.html`. If `.graphify_src/` is gone, run the hook's `mirror()` on every tool and doc, then rebuild.
4. **Where the last chat stopped (21 Nov 2026):**
   - Everything in `todo.md` up to the job hand-off, 3D box fold and 100-card box defaults is done and tested, plus Folio's page curl at the spine (`curlLeaves()`/`bendGeo()`, booklets only; ring, screw, spiral and sleeve pages stay flat) and CardPress duplex/triplex layers (`plyCols()`/`sheetCol()`, Edge view button), and Folio's envelope with liner (`FOLDS.envelope` / `envelopeV`, reuses `buildFold()`; `vFlap()` makes the pointed flap).
   - The graph was rebuilt 21 Nov 2026 the new way (12 tools as `.js` via AST + 3 docs: 1083 nodes, 42 named communities); only this PROJECT.md edit is pending. Known gap: the shared `studio_theme` / `studio_restore` keys are split into one node per tool, so grep for them instead of trusting a graph query; all 12 tools read both.
   - Next ideas are in `docs/ux-review.md` (open items) and `docs/box-study.md`.
   - Local test server: `python -m http.server 8767` in this folder, then open `http://127.0.0.1:8767/`.
5. Then work as below. A PostToolUse hook (`.claude/hooks/graphify_refresh.py`, set in `.claude/settings.json`) mirrors every edited tool or doc into `.graphify_src/` and writes `graphify-out/.needs_update`. **Once at the end of a session's work, if that file exists, run `/graphify --update`** (changed `.js` are re-parsed free; a changed `.md` needs the Haiku subagent; delete the flag afterwards). The hook only runs when the session starts in this folder; otherwise call its `mirror()` by hand for each edited file.

**Who and what.** The owner is **DX5536**, who runs a small letterpress print business (menus, cards, stationery) in Germany. This folder is the GitHub repo [DX5536/LetterpressPrintTools](https://github.com/DX5536/LetterpressPrintTools), branch `master`, and is called **Letterpress Studio**: offline single-file HTML tools plus a home page.

**How the owner works with Claude.**
- **Never commit or push.** When work is done, write a commit message in the reply; the owner reviews and pushes in GitKraken.
- Ponytail style: smallest complete change, no speculative features, a one-line self-check (`console.assert`) for risky logic, honest notes on what was not tested.
- Test in the browser (see Testing) before saying something works. Check light and dark mode and text contrast (WCAG AA 4.5:1) for new UI.
- Run explorations (wide searches, reading code to find where something lives) in a Haiku subagent (`Agent` with `model: "haiku"`, type `Explore`) to save tokens; only its summary comes back.
- Replies are compact, to save context: a few terse lines of what changed, what was tested, what was not, then the commit message. No explanations, reasoning, background or option lists unless the owner asks. Progress notes during work are one short line or none.
- New tools get: a Studio card in `index.html`, their storage prefix in the backup list there, a README row (tools, shortcuts, data keys, credits), and an entry in this file.

**The tools** (Studio order, colour):

| # | File | Colour | Notes |
|---|------|--------|-------|
| 1 | `PrintNest_v7_2.html` | teal #2fb592 / #3cc9a8 | two modes (`setNestMode`, switch in the top bar, `?plates` in the URL, last mode in `plategang_mode`): Paper sheet nests artwork and exports PDF (settings in the URL hash); Plates is the former PlateGang (packing `pack()` MaxRects with self-checks, film PDF, settings `plategang_settings_v1`). Bundles pdf.js + pdf-lib |
| 2 | `PaperGuillotineAssistant_v3.2.html` | amber #d99a2b / #E0A030 | cut program; `plan1D` has a self-check |
| 3 | `Folio_v1.html` | violet #8b6ad8 / #a98bf0 | 3D menu/booklet proof (three.js r149, pdf.js, pdf-lib); covers are `boardGeo()` (rounded, bevelled, triangle groups top/bottom/edge so outside, inside and edge can differ), cover grain is `normalTex()` (generated leather/linen/wood normal maps at a real mm scale), sheets have paper edges; shadows redraw only when `need()` is called or something moves (`R.shadowMap.autoUpdate=false`), so call `need()` after moving objects; logo sliders move the decal live (`liveDecal`); cover relief (blind deboss/emboss, stamped foil) is `reliefMaps()` (self-check on direction); page impression is `pressTex()` (page darkness = plate, cached per page and depth); `cornerCaps()` adds metal corners, large rings add a mechanism plate in the gutter; folded leaflets use `FOLDS` (panel tree with hinges) and `buildFold()`; spiral uses `COILS` + 3:1/2:1 pitch |
| 4 | `CardPress_v1.html` | gold #c79a12 (button and text #7a5c00 light, text #f0c94a dark) | 3D business card (three.js r149, pdf.js, pdf-lib); the card floats and the camera orbits it (front light `sun`, mirrored `rim` light for the back). One element list → `masks(side,k)` (one canvas per plate: ink colour, foil, blind, emboss) feeds both the textures (fast pass at `PXMM_FAST` while editing, full `PXMM` after a pause) (`buildSide`: colour, height → normal, roughness/metal, displacement, shape alpha) and the plate PDF. `inkOnPaper()` (transparent ink = paper × ink, opacity mixes in the ink colour) has a self-check. Imported PDFs: `findInks`/`separate` (self-check) turn each ink colour into a mask at preview and 1200 dpi; the PDF lives in the tab only. Both sides are edited alike: lines carry `side`, the logo has `logoF`/`logoB`; `isRaised()` / `keyRaised()` (emboss, or ink/foil with `rise` → key suffix `:up`). `buildSide(side,k,L,LO)` also takes the other side's masks: an emboss there is a recess here (mirrored), a deep impression on ≤350 g a ghost bump. `clashes()` (self-check, run at boot) flags reliefs pushing the sheet opposite ways within 1 mm; `PAP()` is the paper in use (custom colour via `labHex()`, self-check). The paper tooth is a seamless 768 px scan tile of Drawing paper texture 14 (`TEX_SRC`, 58 mm), stored in scratchpad `paper_tex.b64` and inserted by `cp_assemble.py` at `__PAPER_TEX__`; the foil edge uses its own environment `EDGE_ENV`. Holographic foil overlay = same grating shader as Folio, plus the face normal map (impression walls, paper tooth) and sand facets |
| 5 | `CMYK-PaintMixer_v6.html` | magenta #e5007e (CMYK set) | two views (`setView`, `?check` in the URL, last view in `cmyk_pm_view`): Mix (ink recipes) and Check artwork, the former Preflight (`analyze()` pure with self-checks, settings `preflight_settings_v1`) plus ink usage & cost (`inkGrams()` with a self-check; **Mix** calls `window.pmMix(hex, grams)`). Bundles pdf.js for the check |
| 6 | `Stouffer_Calculator_and_Document_v2.1.html` | blue #3d6fd1 / #1045ab | plate exposure; `stepMultiplier` self-check |
| 7 | `PressQuote_v1.html` | lime #7cb342 (text #3f6a12 light / #9ccc65 dark) | job pricing, one-page quote + job ticket PDFs, letterhead; bundles pdf-lib |
| 8 | `Dielines_v1.html` | slate #5f7186 (button and text #4a5a6e light, text #a9b9cc dark) | stationery dielines; bundles pdf-lib; templates in `T` (each `build(p)` returns cut/score/glue/labels in mm), `offset()` for bleed/safe and the ticket edge have self-checks; a template may return `base`/`safeIn` (bleed from the flat box, not the teeth) and `perf` lines; one `layout()` feeds preview, PDF and SVG Boxes use `boxDims()` (inside/outside + board) and `tray()`; several pieces return `pieces` (each gets its own bleed/safe). The 3D fold preview is `foldModel(type,p)` → a panel tree (`N`, hinges `H_` with edge, angle, slider span, direction) drawn by `foldEl()` in CSS 3D; never put clip-path or filter on a panel with children (it flattens the 3D). |
| 9 | `JobBoard_v1.html` | cyan #0aa6c8 (button and text #0a6f86 light, text #5cd0ea dark) | kanban of orders, no libraries; `STAGES` (with tool links), `flags()` is pure with self-checks; `clean()` validates every stored job; imports accepted quotes from `pressquote_quotes_v1` (read only, matched by quote id) |
| 10 | `PaperStock_v1.html` | purple #9b4dca (button and text #7a35a3 light, text #d3a4f0 dark) | paper inventory, no libraries; `perSheet`, `level`, `packsToOrder`, `apply` are pure with self-checks; `clean()` validates stored papers; no keyboard number on the Studio home (keys stop at 0 = tool 10) |
| 11 | `Impression_v1.html` | red-orange #e4572e (button and text #b33a17 light, text #ff8a65 dark) | packing calculator + press log, no libraries; `packingFor`, `caliperFrom`, `averages` are pure with self-checks; type high 23.32 mm; the only tool that writes another tool's storage: four keys of `pressquote_settings_v1`, after a confirm dialog, with Undo. Packing numbers come from the owner's own kiss setting, never from built-in values |

`index.html` is the Studio home (cards three per row, keys 1–9 and 0 for tools 1–10, one-file backup of every tool's storage).

**Editing lessons:** the Bash tool collapses `\\` to `\` inside heredocs, so write any Python patch that contains backslashes (regexes, `\n`) to a file with the Write tool first. `cp_assemble.py` finds the bundled libraries by their content (licence headers), because PrintNest and Folio now start with a small theme script.

**Design language:** every tool uses the studio look: Segoe UI stack, 10 px controls / 14 px cards, its own accent with tinted neutrals, light and dark. The theme lives in one key, `studio_theme` (`light`/`dark`, absent = follow the system); never save it on load, only when the user picks one. The tool name in the header is the page's only `<h1>` (`.tool-name` keeps the old look). No version badges in headers.

**Holographic foil** (Folio and CardPress) follows holospot (MIT, credited in the code): per pixel, each scene light gives the wavelength λ = d·|(L+V)·ĝ|/m for orders 1–3, bright only where (L+V) along the grooves is small; the groove field (straight, stripes, Voronoi shards, glitter flakes, swirl) makes each foil. Keep the scene lights and the hologram uniforms in step (`syncHolo` in Folio).

**Merged tools.** A tool that is really a mode of another lives inside it: PlateGang is PrintNest's Plates mode, Preflight is PaintMixer's Check artwork view. The guest UI runs in a shadow root (`#plateMode`, `#checkView`) built from a `<template>`, so its CSS and ids cannot clash with the host; its colour tokens map onto the host's. Its old storage keys are kept. Prefer adding a mode to an existing tool over a new file when the job is a sub-task of that tool.

## Hard rules

- **One file per tool, fully offline.** No CDNs, web fonts or external requests. Libraries are inlined (pdf.js with its worker as `<script type="text/plain" id="pdfWorkerSrc">`, pdf-lib, three.js). Copy them from an existing tool when a new one needs them. Never add a build step. One agreed exception: Folio loads Google Fonts on demand when online; its built-in and installed fonts must keep working offline, and font names are checked before they go into a URL.
- **Never break saved data.** Storage keys are listed in `README.md`. Do not rename a key without migrating the old one (see PaintMixer's `OLD_STORE`). Every `localStorage` read/write stays in `try/catch`.
- **Studio restore signal.** After a restore (or its undo) `index.html` writes `studio_restore`; each tool listens for that key only and reloads (Folio with files loaded stops saving and asks for a reload instead). Never reload on a tool's own keys: two open tabs would reload each other forever.
- **Imported files are untrusted.** Validate shape and keep only expected keys/types; ids that end up in HTML attributes must be sanitised. Prefer merge + Undo toast over `confirm()` for anything that replaces data.
- **Workshop calibration is user-facing truth.** Exposure maths (`2^(diff/2)` per Stouffer step), ink optics, gauge/mm values, pricing (`cost()` in PressQuote: unit × qty = net) and the artwork-check limits must not change without an explicit request and a check against known values.
- **PressQuote privacy.** Bought-in items (suppliers such as WIRmachenDRUCK or Alibaba) are internal: they may appear in the cost breakdown and on the job ticket, never in `layQuote`, `jobLine` or the e-mail text.
- Respect `prefers-reduced-motion`, keep `:focus-visible` outlines, label every control.

## Editing

- The files are large. Read by line range or grep; don't read the vendored library scripts. In Folio, PressQuote and the single-purpose tools the app code is the last `<script>`. In PrintNest and PaintMixer the host app script comes first, then the guest script (`window.PG` / `window.PF` IIFE over the shadow root), then a one-line script that restores the mode.
- Folio uses `THREE.ColorManagement.legacyMode=false`; keep it, or every colour renders too light.
- `pmrem.fromScene(scene, sigma, near, far)`: the far plane must reach the environment's walls (default 100), or every reflection is black and metal foil looks raised.
- Bumping a version: copy the file to the new name, then update the link in `index.html` and the table in `README.md`.
- Each tool header has a `.studio-home` link back to `index.html`, and the author credit: `<meta name="author" content="DX5536">`, a comment with the repo URL in `<head>`, and a `.studio-gh` link (GitHub mark + "DX5536") at the right end of the header. Keep all of them when restyling or adding a tool, so a downloaded copy always points back to the repo.
- One colour per tool (table above), shared by its Studio card (`--c` in `index.html`), its accent tokens and its tab icon. Tab titles end in " · Letterpress Studio".
- Edit the HTML files directly; there is no source copy elsewhere.

## Testing

`.claude/launch.json` defines a `static` server (`python -m http.server 8765`). If the preview tool can't use it, run `python -m http.server <port>` from this folder in the background. Open each page, check the console for errors, and run the main flow:

- PrintNest: "Try a sample" → Order panel → Export PDF.
- Guillotine: change sheet/finished size → program updates → Run at machine.
- Folio: Try a sample → turn pages → each product type → Check panel → Order PDF; for a saddle booklet, the imposed PDF.
- PaintMixer: set a target → recipe appears → Weigh it out.
- Stouffer: enter an exposure + target/result steps → correction shows → Save entry → Load/Delete/Undo.
- PressQuote: change quantities and options → tiers and breakdown update → Save quote (gets Q-YYYY-NNN) → Quote PDF / Job ticket PDF (each must stay one page; text shrinks before a second page) → status chips → saved list Open/Copy/Delete/Undo. With a letterhead set, the quote text starts below "Text starts below".
- PaintMixer Check artwork: open a PDF → plates per page, findings, overlays, click an ink for its plate view, ink usage table (change pieces), Mix → mixer gets the colour and batch weight, Copy report. Needs the browser pane visible (pdf.js).
- PrintNest Plates: switch to Plates → add artwork (PNG/JPG work even with the pane hidden; PDFs need pdf.js) → plates and saving → Film PDF normal, then mirrored + negative (render the PDFs) → switch back to Paper sheet and Try a sample.
- Folio folds: Product → Folded leaflet → each fold type steps Closed → Half open → Open inside → Open outside; spiral: coil loops and pitch. Test PDFs from the owner live outside the repo; copy one in as `_test_*.pdf` for a test and delete it afterwards.
- Dielines: each template → layer chips → Design template PDF, Die-maker PDF, SVG (render the PDFs: cut magenta, score cyan dashed, legend fits on narrow pages; tapered labels: cup arcs face up, bottle shoulders face down).
- Job board: New job → move with buttons and drag → edit, delete, Undo; seed `pressquote_quotes_v1` with an accepted quote → From PressQuote. Test on the 127.0.0.1 server and remove the seeded keys afterwards.
- Paper & stock: Add stock (size preset fills mm) → Use / Receive (packs) / Stock count → Undo → Low only → Copy reorder list. Remove `stock_items_v1` from the test origin afterwards.
- Impression: add a press → plate, gsm, depth → packing and type-high lines; log 3 runs (job list from `jobboard_jobs_v1`) → averages → Update PressQuote defaults → Undo restores the old settings. Remove the seeded keys afterwards.
- CardPress: each paper (white, grey, black cotton) with ink, foil, blind and emboss lines and a logo → drag, Turn over, Tilt, light slider → Plate files PDF (render it: proof, one page per plate per side, cut line for shaped cards). Dark paper must show the ink warning.
- Studio home: Download backup, Restore from file, Undo.

Hard-reload (`?v=N`) after edits; the static server lets the browser cache pages. Self-checks are `console.assert` messages ending in "changed": filter the console by that word (not by the page URL). Console logs stay across page loads in the same tab, so an old message can look current; re-run the check in the page to be sure. When the browser pane is hidden, pdf.js and three.js stop drawing; ask the owner to show the pane, or test the pure functions directly. To look at a generated PDF, post its bytes to a tiny local server and render it with Python (`pymupdf`).
