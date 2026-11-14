# Letterpress Studio

Offline workshop tools for a letterpress print business. Each tool is one self-contained HTML file: no install, no internet, nothing uploaded.

Open **`index.html`** to get the Studio home page, which links to every tool and handles backups. Each tool has its own colour, used on its Studio card, its buttons and its browser-tab icon: PrintNest teal, Guillotine amber, Folio violet, PaintMixer magenta (CMYK), Stouffer blue.

## Tools

| Step | File | What it does |
|------|------|--------------|
| 1 · Artwork | `PrintNest_v7_2.html` | Nests PDFs and images on the smallest sheet, adds cutting lines, crop marks and bleed, picks a colour profile, and gives the size to order. Exports a print-ready PDF. |
| 2 · Paper | `PaperGuillotineAssistant_v3.2.html` | Plans how to cut finished pieces from a parent sheet, writes the guillotine cut program, steps through it at the machine (run mode keeps the screen on), and tracks blade and cutting-stick wear. |
| 3 · Client proof | `Folio_v1.html` | 3D preview of a menu or booklet from a PDF/JPG/PNG: 11 product types (sleeve, screw-post, ring, cord, corner, wood board, clipboard, card, tri-fold, saddle-stitched, perfect bound), cover material/colour/stitching, logo (SVG, PDF or transparent PNG) and/or typed text in 4 built-in fonts, fonts installed on the computer (work offline) or 27 Google fonts (any Google font by name; needs the internet), 38 supplier foil colours incl. moving holographic foils, 8 paper finishes, 8 light settings with side-by-side compare. Detects DIN/US size and bleed, flags artwork in the binding area, imposes saddle-stitch spreads, and exports an order & proof PDF plus a supplier request. Bundles three.js r149 (MIT). |
| 4 · Ink | `CMYK-PaintMixer_v6.html` | Matches a target colour (CMYK/RGB/HSL, wheel or picked from an image) with the inks you own, and gives a recipe in grams with a printable mixing ticket. |
| 5 · Plate | `Stouffer_Calculator_and_Document_v2.1.html` | Reads a 21-step Stouffer gauge and corrects the photopolymer exposure (√2 per step). Has a phase timer, test-strip planner, UV dose/distance maths, a step-wedge generator, a saved session log and a printable report. |

## Keyboard shortcuts

- **Studio home:** `1`–`5` open a tool.
- **Folio:** `←/→` turn pages, `F`/`R`/`T` front, reading and top view, drag the logo on the closed cover to move it, `A` turn slowly, `C` compare lights, `S` save image, `Ctrl+E` order PDF.
- **Stouffer:** `Ctrl+S` saves the session, `Space` starts/pauses the timer.
- **PrintNest:** `1`–`6` panels, `+`/`-`/`0` zoom, `[`/`]` sheets, `Ctrl+O` add files, `Ctrl+V` paste an image, `Ctrl+E` export, `Alt+↑/↓` move a file in the list, `?` help.

## Where your data lives

Everything is stored in the browser's `localStorage` on this computer:

| Tool | Keys |
|------|------|
| PaintMixer | `cmyk_paintmixer_app2`, `cmyk_paintmixer_theme`, `cmyk_pm_*` |
| Guillotine Assistant | `pga3_*` (machines, maintenance, session, finder, UI), `paperGuillotinePresets_v1` (presets) |
| Stouffer Calculator | `stoufferCalc_entries_v1` (log), `stoufferCalc_draft_v2`, `stoufferCalc_theme_v1` |
| PrintNest | nothing stored; settings live in the page address (bookmark it) |
| Folio | `folio_settings_v1` (choices and order fields; files are not stored) |
| Studio home | `studio_theme`, `studio_last` |

Clearing browser data deletes all of it. Use **Studio backup → Download backup** on the home page regularly; **Restore from file** merges a backup back in and can be undone right after.

> The one-file backup works when the tools share browser storage: Chrome and Edge do this for files opened from the same folder, and so does any local web server. Firefox keeps each `file://` page separate; there, use each tool's own export button.

## Running locally

Double-click any `.html` file. To serve the folder instead (shared storage in every browser):

```bash
python -m http.server 8765
```

then open <http://localhost:8765/>.

## Version history

The version is in each file name. Keep the old file when you make a new version, so bookmarks and saved data keys keep working; storage keys only change on purpose, with a migration (PaintMixer still reads its v3 key).
