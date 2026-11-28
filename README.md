# Letterpress Studio

**Free, offline workshop tools for a letterpress print shop**: nest artwork, plan guillotine cuts, show clients a 3D menu proof, mix ink, expose photopolymer plates, quote the job and check artwork before plates.

Every tool is a single HTML file. No install, no account, no server: download it, double-click it, and it works, even without internet. Your files and data never leave your computer.

Made by **[DX5536](https://github.com/DX5536)** · [github.com/DX5536/LetterpressPrintTools](https://github.com/DX5536/LetterpressPrintTools)

---

## Get started

1. **Download** the repository: the green **Code** button → **Download ZIP**, or `git clone https://github.com/DX5536/LetterpressPrintTools.git`.
2. **Unzip** and open **`index.html`** in Chrome or Edge (Firefox and Safari work too; see [Good to know](#good-to-know)).
3. Pick a tool. Each page has a link back to this repository (the **DX5536** button at the top right), so you can always find updates.

## The tools

| # | Tool | File | What it does |
|---|------|------|--------------|
| 1 | **PrintNest** | `PrintNest_v7_2.html` | Two modes. **Paper sheet** nests PDFs and images on the smallest sheet: copies per file, page ranges, rotation, cutting lines, crop marks, bleed, edge fill and colour profiles; tells you the size to order and exports a print-ready PDF. **Plates** packs several jobs (PDF pages or 1200 dpi PNG/JPG, with copies) onto as few photopolymer plates as possible (A4, A5, A3, 8 × 10", 9 × 12" or custom, gap and edge margin, turning jobs when it saves space), shows the saving against one plate per job (plate price from PressQuote), and exports the film PDF with vector artwork kept vector, corner ticks, job names, mirror and negative. |
| 2 | **Guillotine Assistant** | `PaperGuillotineAssistant_v3.2.html` | Plans how to cut finished pieces from a parent sheet and writes the cut program with back-gauge values. Run mode steps you through it at the machine (screen stays on) and tracks blade and cutting-stick wear. The sheet can be picked from Paper & stock (size and estimated thickness). |
| 3 | **Folio** | `Folio_v1.html` | 3D client proof for menus and booklets, built like a real book (rounded boards with painted edges, grained leather outside and soft leather inside, woven linen or wood grain, visible paper edges); cover marks in foil (stamped in), blind deboss or blind emboss with real relief; a letterpress impression on the pages (kiss, light, deep); 2, 3, 4 or 6 holes, large metal rings with a ring mechanism, and silver or gold corner protectors from a PDF/PNG/JPG. 12 products (clear-sleeve, screw-post, ring, cord and corner-pocket covers, wood board, clipboard, card, folded leaflet in 8 fold types (Einbruch-, Wickel-, Zickzack-, Fenster-, Doppelparallel-, Kreuzfalz) or an envelope with its liner, straight or pointed flap (outside and liner as 2 PDF pages of the flat sheet), saddle-stitched, perfect bound, spiral/wire binding with 3:1 or 2:1 pitch), leather, linen or wood covers, a logo (SVG, PDF or transparent PNG) or typed text in built-in, installed or Google fonts, 38 foil colours including moving holographic foils, 8 paper finishes and 8 lighting moods with side-by-side compare. It finds the DIN/US size and bleed, flags artwork the binding would hide, imposes saddle-stitch spreads, and exports an order & proof PDF plus a request text for your supplier. Envelopes also come with a pointed flap and side flaps. |
| 4 | **CardPress** | `CardPress_v1.html` | Design a letterpress business card and see it in 3D: text lines on the front and the back (typeface, size, italic/bold, tracking, position) and a logo or ornament (SVG/PNG/JPG) on either side, each printed as ink, foil (the standard range as in Folio: metallics, colours from red to aqua, chrome, matt, white, black, holographic, hologram crystal and sand), deboss (pressed in) or emboss (raised), ink and foil optionally raised in register, with a kiss, light or deep impression. Every emboss shows as a recess on the other side, and on 350 g or lighter a deep impression shows through as a ghost; reliefs that push the paper opposite ways (an emboss over a deboss, or embosses back to back) are flagged while you place them, with the 1 mm house gap. The paper surface is a scan of real cotton paper turned into a height and normal map. Papers include white, pearl, ecru, grey, blush, black and navy cotton (300 g, 600 g, 1200 g duplex), kraft, or your own colour (picker, #hex, or L\*a\*b\* from a spectrophotometer) on a chosen weight; card sizes 85 × 55, US, 90 × 50, square, upright, arch, mini or a custom size, standard round corners R3, R4, R6, R8, R10 and R13, and a painted or foil edge (gold, silver, copper, rose gold, black). Duplex (a second colour on the back) or triplex (a coloured core) boards show as stripes on the edge; the Edge button gives a close side-on view. Import your own artwork PDF (page 1 front, page 2 back): each ink colour in it becomes its own plate, set to ink, foil, blind or emboss. Inks are transparent like real letterpress ink, so they fade on dark or coloured paper (with a warning), and light foils on light paper get a warning too; semi-opaque and opaque (white base) inks are options. The card floats in a softbox studio: drag round to the front and the back (pinch to zoom on a phone, where the card stays on top while you edit), turn it over, tilt it under the light, then save an image or the plate PDF: a proof page (with the die type and height for each emboss and deboss, what shows on the back, and any relief clashes), one 1:1 plate per ink, foil and impression per side (1200 dpi, crop marks, die note) and the cut line for shaped cards. Google Fonts load on demand when online (installed fonts keep working offline). Quote opens a new PressQuote quote with the card's size, paper, plates and finishing. |
| 5 | **PaintMixer** | `CMYK-PaintMixer_v6.html` | Two views. **Mix** matches a target colour (CMYK, RGB, HSL, colour wheel or picked from an image) with the inks you own and gives a recipe in grams, with a weigh-along mode and a printable mixing ticket. **Check artwork** reads an artwork PDF before you make plates: counts the ink colours (one plate and one press run each) with coverage and plate size, flags photos, gradients and tints, lines thinner than your plate limit, gaps that fill in, small text, fonts that are not embedded, large solids and ink close to the trim, shows each colour's plate, and copies a report. Its **ink usage & cost** table estimates the grams and cost per colour for your quantity (coverage × area × pieces × film weight, plus ink-up and PressQuote's spoilage); **Mix** sends that ink and batch weight to the mixer. Check artwork names inks after the spot colours in the PDF (Pantone etc.), saves vector plates as SVG (each ink black, other inks knocked out; positive, right-reading) and hands plates and ink cost to PressQuote. |
| 6 | **Stouffer Calculator** | `Stouffer_Calculator_and_Document_v2.1.html` | Reads a 21-step Stouffer gauge and corrects the photopolymer exposure (√2 per step). Phase timer, test-strip planner, UV dose and lamp-distance maths, step-wedge generator, saved session log and a printable one-page report. The report compares the exposed plate either with the Stouffer gauge (printed at true size, target step outlined) or with your own design (PDF, PNG or JPG at true size), each above a dashed space to glue the plate; with your own design there is no exposure correction. "DL fold" prints the report in three 99 × 210 mm panels, so the glue space stays clear of the folds. Each timer phase shows an animated by-hand guide: exposure (negative, plate face down, a matt black card and a weight pressing it flat on the glass), washout like a platemaker (warm water, 40–50 °C, just over the bristle tips, the plate gliding face down on that water film), drying and post-cure; it can be switched off. |
| 7 | **PressQuote** | `PressQuote_v1.html` | Prices a letterpress job for up to 4 quantities at once: paper (pieces per parent sheet, spoilage, make-ready waste, duplex/triplex), plates, ink mixing, press time, guillotine cuts, finishing (edge painting, deboss, foil, die cutting, envelopes…), items you buy in from suppliers (WIRmachenDRUCK, Alibaba…), design, proofs, markup, discount, minimum order and VAT. Downloads a one-page client quote PDF and a one-page job ticket PDF (supplier orders with order-by dates appear only on the job ticket, never on the client quote), copies an e-mail text, and keeps a list of saved quotes with status. Your business details, logo and rates are set once, and you can upload your own designed quote paper (PDF, PNG or JPG letterhead). Quote numbers count per day (Q01-21-11-2026). Quotes and the e-mail text in English or German, paper options on the quote, CSV export of saved quotes, papers from Paper & stock fill the sheet size and price. |
| 8 | **Dielines** | `Dielines_v1.html` | Cut and fold templates for stationery: envelopes (C6, DL, C5, C4, B6, square, US A7 with pointed, straight or round flap), envelope liners, folded cards (book, tent, tri-fold), hang tags with hole, coasters, belly bands, business cards, wrap-around labels for jars, bottles, candles and tins (diameter, part or full wrap, overlap) and tickets (zigzag or scalloped edges, tear-off stub with perforation and round or V notches). Shows cut, score, perforation, bleed, safe area and glue, and exports a design template PDF for the designer, a die-maker PDF with only cut, score and perforation lines, and a layered SVG. **Boxes** for cards and A6 (after box makers' parametric models): tuck box (reverse or straight tuck), drawer box (tray + sleeve with thumb cut and window), lid & base box and pillow box. Size them by the inside (contents) or the outside, pick the board and the cutting size follows; the size bar shows inside, outside and flat size. **Business cards** in die-cut shapes a corner punch cannot make: inverted corners, bracket label, scalloped, postage-stamp or wavy edge, index tab, arch top, fishtail end, thumb notch, hexagon, circle and folded tent, with an optional circle, heart or slot window. **Copy supplier spec** puts style, sizes, board and line counts on the clipboard for ordering from a box maker. **3D fold** folds each box from flat to closed (slider, replay, drag to turn): the tuck box closes its flaps and tongues, the drawer sleeve slides over the tray, the lid drops onto its base; the pillow box is shown without its curved ends. PDF layout can repeat one template on a sheet (SRA3 up to 70 × 100 cm) for the die forme. |
| 9 | **Job board** | `JobBoard_v1.html` | Every order on one board: New → Proof sent → Approved → Plate → Printing → Cutting → Delivered. Drag cards or use the arrow buttons; each stage links to the tool you need there. Overdue jobs, jobs due within two days and proofs unanswered for 3 days stand out. Brings in quotes marked "Accepted" in PressQuote with client, quantity, due date and job details. Print a job ticket from a card, Delivered CSV; when a job moves to Printing it offers to take the quote's paper off Paper & stock (with Undo). |
| 10 | **Paper & stock** | `PaperStock_v1.html` | Every paper you keep: maker, weight, colour, sheet size, pack size and price. Shows sheets on hand, cost per sheet and stock value; log what you use, receive or count (with a note such as the quote no., and Undo). Papers at or below their reorder level move to the top, and "Copy reorder list" gives a text list with packs to order (back up to twice the reorder level), cost and supplier. Uses PressQuote's currency. Sheets come off automatically when a job starts printing on the Job board. |
| 11 | **Impression** | `Impression_v1.html` | Packing calculator: from one known kiss setting per press, works out the packing for a new stock caliper (or an estimate from g/m²), plate (KF95, KF152 or other) and impression depth, in sheets of your packing paper; shows how far the plate surface is from type high (23.32 mm) and when to reset the rollers. Press log per run: make-ready, waste, time, impressions, spoilage, ink, packing used; job names come from the Job board. After 3 runs the averages can update PressQuote's make-ready, waste, speed and spoilage defaults (with Undo). |

`index.html` is the **Studio home**. A **For clients** row on top opens CardPress in client mode (`CardPress_v1.html?client`: Save image is the main button, plate files are hidden, a short intro explains the steps) and Folio. Below it, the home links every tool in workshop order (Artwork → Paper → Proof → Cards → Ink → Plate → Quote → Dielines → Jobs → Stock → Press) and backs up all your saved data in one file. Each tool has its own colour on its card, buttons and browser-tab icon: PrintNest teal, Guillotine amber, Folio violet, CardPress gold, PaintMixer magenta, Stouffer blue, PressQuote lime, Dielines slate, Job board cyan, Paper & stock purple, Impression red-orange.

## Keyboard shortcuts

- **PrintNest:** paper sheet: `1`–`6` panels, `+` / `-` / `0` zoom, `[` / `]` sheets, `Ctrl+O` add files, `Ctrl+V` paste an image, `Ctrl+E` export, `Alt+↑/↓` move a file, `?` help; plates: `Ctrl+E` film PDF.
- **Folio:** `←` / `→` turn pages, `F` / `R` / `T` front, reading and top view, `A` turn slowly, `C` compare lights, `S` save an image, `1`–`7` panels, `Ctrl+E` order PDF. Drag the logo on the closed cover to move it.
- **CardPress:** drag to turn the card round, wheel or pinch to zoom, double-click to reset, `Ctrl+E` plate PDF.
- **PaintMixer:** `Ctrl+S` save a swatch, `Ctrl+P` print a mixing ticket; in Check artwork `←` / `→` pages, `+` / `-` / `0` zoom.
- **Stouffer:** `Ctrl+S` save the session, `Space` start/pause the timer.
- **PressQuote:** `Ctrl+S` save the quote, `Ctrl+P` download the client quote PDF, `Alt+N` new quote.
- **Dielines:** `Ctrl+E` design template PDF.
- **Job board:** `N` new job, `/` search, `Esc` close the job form.
- **Paper & stock:** `N` add stock, `/` search.
- **Studio home:** `1`–`9` and `0` open tools 1–10.

## Your data

Everything is saved in your browser's local storage on this computer. Nothing is uploaded.

| Tool | Saved under |
|------|-------------|
| All tools | `studio_theme`: light or dark, shared by the whole studio (no value = follow the system) |
| PaintMixer | `cmyk_paintmixer_app2`, `cmyk_pm_*` (incl. `cmyk_pm_view`, the last view); Check artwork: `preflight_settings_v1` (limits and ink-usage inputs); your PDFs are not stored |
| Guillotine Assistant | `pga3_*` (machines, maintenance, session, finder, UI), `paperGuillotinePresets_v1` (presets) |
| Stouffer Calculator | `stoufferCalc_entries_v1` (log), `stoufferCalc_draft_v2` |
| Folio | `folio_settings_v1` (choices and order fields; your files are not stored) |
| PressQuote | `pressquote_settings_v1` (business details, logo, rates), `pressquote_quotes_v1` (saved quotes), `pressquote_draft_v1`, `pressquote_letterhead_v1` Reads `stock_items_v1`. Reads and removes `pressquote_incoming_v1`, the hand-off CardPress and PaintMixer write before opening `PressQuote_v1.html?from=<tool>`. |
| Dielines | `dielines_settings_v1` (template, sizes per template, bleed, safe margin, visible layers) |
| Job board | `jobboard_jobs_v1` (jobs with stage dates); reads `pressquote_quotes_v1` but never writes it. PressQuote, Folio and CardPress read a job when opened from the board (`?job=<id>`) |
| Paper & stock | `stock_items_v1` (papers with the last 60 stock changes); reads the currency from `pressquote_settings_v1` The Job board lowers `onHand` (and logs it) when a job starts printing. |
| Impression | `impression_data_v1` (presses, calculator inputs, press log); reads `jobboard_jobs_v1`; writes only `mrMin`, `mrWaste`, `speed`, `spoil` in `pressquote_settings_v1`, and only when you press Update |
| PrintNest | paper sheet settings live in the page address, so bookmark it; Plates: `plategang_settings_v1` (plate size, gap, prices, film options), `plategang_mode` (last mode); artwork is not stored |
| CardPress | `cardpress_settings_v1` (card, paper, lines, processes, the logo as an image when it fits) |
| Studio home | `studio_theme`, `studio_last` |

Clearing your browser data deletes all of it. Use **Studio home → Download backup** now and then. **Restore from file** merges a backup back in, can be undone straight away, and refreshes any tool tab that is open.

## Good to know

- **Browsers:** made for current Chrome and Edge. Firefox and Safari run the tools, but keep each file's storage separate when opened straight from the folder, so the one-file backup sees less there; use each tool's own export, or run a local server (below).
- **Internet:** only Folio's Google Fonts use it, and only when you pick one (Google then sees your computer's address). Built-in and installed fonts always work offline.
- **Accuracy:** colours, foils, paper and lighting on screen are a guide. Check a printed or physical proof before production.
- **Run as a local server** (optional, gives every browser shared storage):

  ```bash
  python -m http.server 8765
  ```

  then open <http://localhost:8765/>.

## Contributing

Bug reports and ideas are welcome in [Issues](https://github.com/DX5536/LetterpressPrintTools/issues). The working rules for this code base (offline, one file per tool, storage keys, testing) are in [`PROJECT.md`](PROJECT.md).

Versions are in the file names. A new version is a new file, so old bookmarks and saved data keep working.

## Credits

Built by **DX5536** with Claude Code.

Letterpress Studio is released under the [MIT licence](LICENSE).

Bundled third-party libraries, each under its own licence: [pdf.js](https://github.com/mozilla/pdf.js) (Apache-2.0) in PrintNest, Folio, PaintMixer and Stouffer, [pdf-lib](https://github.com/Hopding/pdf-lib) (MIT) in PrintNest, Folio, CardPress, PressQuote and Dielines, and [three.js](https://github.com/mrdoob/three.js) r149 (MIT) in Folio and CardPress. The holographic foils in Folio and CardPress follow the method of [holospot](https://github.com/dmitrykurash/holospot) by Dmitry Kurash (MIT).
