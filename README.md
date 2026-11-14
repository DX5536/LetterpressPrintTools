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
| 1 | **PrintNest** | `PrintNest_v7_2.html` | Nests PDFs and images on the smallest sheet: copies per file, page ranges, rotation, cutting lines, crop marks, bleed, edge fill and colour profiles. Tells you the size to order and exports a print-ready PDF. |
| 2 | **Guillotine Assistant** | `PaperGuillotineAssistant_v3.2.html` | Plans how to cut finished pieces from a parent sheet and writes the cut program with back-gauge values. Run mode steps you through it at the machine (screen stays on) and tracks blade and cutting-stick wear. |
| 3 | **Folio** | `Folio_v1.html` | 3D client proof for menus and booklets from a PDF/PNG/JPG. 11 products (clear-sleeve, screw-post, ring, cord and corner-pocket covers, wood board, clipboard, card, tri-fold, saddle-stitched, perfect bound), leather, linen or wood covers, a logo (SVG, PDF or transparent PNG) or typed text in built-in, installed or Google fonts, 38 foil colours including moving holographic foils, 8 paper finishes and 8 lighting moods with side-by-side compare. It finds the DIN/US size and bleed, flags artwork the binding would hide, imposes saddle-stitch spreads, and exports an order & proof PDF plus a request text for your supplier. |
| 4 | **PaintMixer** | `CMYK-PaintMixer_v6.html` | Matches a target colour (CMYK, RGB, HSL, colour wheel or picked from an image) with the inks you own and gives a recipe in grams, with a weigh-along mode and a printable mixing ticket. |
| 5 | **Stouffer Calculator** | `Stouffer_Calculator_and_Document_v2.1.html` | Reads a 21-step Stouffer gauge and corrects the photopolymer exposure (√2 per step). Phase timer, test-strip planner, UV dose and lamp-distance maths, step-wedge generator, saved session log and a printable report. |
| 6 | **PressQuote** | `PressQuote_v1.html` | Prices a letterpress job for up to 4 quantities at once: paper (pieces per parent sheet, spoilage, make-ready waste, duplex/triplex), plates, ink mixing, press time, guillotine cuts, finishing (edge painting, deboss, foil, die cutting, envelopes…), items you buy in from suppliers (WIRmachenDRUCK, Alibaba…), design, proofs, markup, discount, minimum order and VAT. Downloads a one-page client quote PDF and a one-page job ticket PDF (supplier orders with order-by dates appear only on the job ticket, never on the client quote), copies an e-mail text, and keeps a list of saved quotes with status. Your business details, logo and rates are set once, and you can upload your own designed quote paper (PDF, PNG or JPG letterhead). |
| 7 | **Preflight** | `Preflight_v1.html` | Checks an artwork PDF before you make plates: counts the ink colours (one plate and one press run each) with coverage and plate size, flags photos, gradients and tints, lines and specks thinner than your plate limit, gaps that fill in, text under 6 pt, fonts that are not embedded, large solids and ink close to the trim. Shows everything on the page, shows each colour's plate on its own, saves a plate preview PNG and copies a report. |

`index.html` is the **Studio home**: it links every tool in workshop order (Artwork → Paper → Proof → Ink → Plate → Quote → Check) and backs up all your saved data in one file. Each tool has its own colour on its card, buttons and browser-tab icon: PrintNest teal, Guillotine amber, Folio violet, PaintMixer magenta, Stouffer blue, PressQuote lime, Preflight red-orange.

## Keyboard shortcuts

- **Studio home:** `1`–`7` open a tool.
- **PrintNest:** `1`–`6` panels, `+` / `-` / `0` zoom, `[` / `]` sheets, `Ctrl+O` add files, `Ctrl+V` paste an image, `Ctrl+E` export, `Alt+↑/↓` move a file, `?` help.
- **Folio:** `←` / `→` turn pages, `F` / `R` / `T` front, reading and top view, `A` turn slowly, `C` compare lights, `S` save an image, `1`–`7` panels, `Ctrl+E` order PDF. Drag the logo on the closed cover to move it.
- **PaintMixer:** `Ctrl+S` save a swatch, `Ctrl+P` print a mixing ticket.
- **Stouffer:** `Ctrl+S` save the session, `Space` start/pause the timer.
- **PressQuote:** `Ctrl+S` save the quote, `Ctrl+P` download the client quote PDF, `Alt+N` new quote.
- **Preflight:** `←` / `→` pages, `+` / `-` / `0` zoom.

## Your data

Everything is saved in your browser's local storage on this computer. Nothing is uploaded.

| Tool | Saved under |
|------|-------------|
| PaintMixer | `cmyk_paintmixer_app2`, `cmyk_paintmixer_theme`, `cmyk_pm_*` |
| Guillotine Assistant | `pga3_*` (machines, maintenance, session, finder, UI), `paperGuillotinePresets_v1` (presets) |
| Stouffer Calculator | `stoufferCalc_entries_v1` (log), `stoufferCalc_draft_v2`, `stoufferCalc_theme_v1` |
| Folio | `folio_settings_v1` (choices and order fields; your files are not stored) |
| PressQuote | `pressquote_settings_v1` (business details, logo, rates), `pressquote_quotes_v1` (saved quotes), `pressquote_draft_v1`, `pressquote_letterhead_v1`, `pressquote_theme` |
| Preflight | `preflight_settings_v1` (limits), `preflight_theme`; your PDFs are not stored |
| PrintNest | nothing stored; settings live in the page address, so bookmark it |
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

Bug reports and ideas are welcome in [Issues](https://github.com/DX5536/LetterpressPrintTools/issues). The working rules for this code base (offline, one file per tool, storage keys, testing) are in [`CLAUDE.md`](CLAUDE.md).

Versions are in the file names. A new version is a new file, so old bookmarks and saved data keep working.

## Credits

Built by **DX5536** with Claude Code.

Bundled third-party libraries, each under its own licence: [pdf.js](https://github.com/mozilla/pdf.js) (Apache-2.0) in PrintNest, Folio and Preflight, [pdf-lib](https://github.com/Hopding/pdf-lib) (MIT) in PrintNest, Folio and PressQuote, and [three.js](https://github.com/mrdoob/three.js) r149 (MIT) in Folio.
