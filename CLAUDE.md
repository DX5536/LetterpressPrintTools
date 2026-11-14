# CLAUDE.md

Guidance for Claude when working on this folder. `README.md` is the public front page (for users); this file is for whoever edits the code. `todo.md` holds the ideas for new tools.

## Continue from here (read this first after a cleared chat)

**Who and what.** The owner is **DX5536**, who runs a small letterpress print business (menus, cards, stationery) in Germany. This folder is the GitHub repo [DX5536/LetterpressPrintTools](https://github.com/DX5536/LetterpressPrintTools), branch `master`, and is called **Letterpress Studio**: offline single-file HTML tools plus a home page.

**How the owner works with Claude.**
- **Never commit or push.** When work is done, write a commit message in the reply; the owner reviews and pushes in GitKraken.
- Ponytail style: smallest complete change, no speculative features, a one-line self-check (`console.assert`) for risky logic, honest notes on what was not tested.
- Test in the browser (see Testing) before saying something works. Check light and dark mode and text contrast (WCAG AA 4.5:1) for new UI.
- Replies are short: what changed, what was tested, what was not, then the commit message.
- New tools get: a Studio card in `index.html`, their storage prefix in the backup list there, a README row (tools, shortcuts, data keys, credits), and an entry in this file.

**The tools** (Studio order, colour):

| # | File | Colour | Notes |
|---|------|--------|-------|
| 1 | `PrintNest_v7_2.html` | teal #2fb592 / #3cc9a8 | nests artwork on a sheet, exports PDF; bundles pdf.js + pdf-lib; settings in the URL hash |
| 2 | `PaperGuillotineAssistant_v3.2.html` | amber #d99a2b / #E0A030 | cut program; `plan1D` has a self-check |
| 3 | `Folio_v1.html` | violet #8b6ad8 / #a98bf0 | 3D menu/booklet proof (three.js r149, pdf.js, pdf-lib) |
| 4 | `CMYK-PaintMixer_v6.html` | magenta #e5007e (CMYK set) | ink recipes |
| 5 | `Stouffer_Calculator_and_Document_v2.1.html` | blue #3d6fd1 / #1045ab | plate exposure; `stepMultiplier` self-check |
| 6 | `PressQuote_v1.html` | lime #7cb342 (text #3f6a12 light / #9ccc65 dark) | job pricing, one-page quote + job ticket PDFs, letterhead; bundles pdf-lib |
| 7 | `Preflight_v1.html` | red-orange #e4572e (text #b33a17 / #ff8a65) | artwork checks before plates; bundles pdf.js; `analyze()` is pure with self-checks |

`index.html` is the Studio home (cards three per row, keys 1–7, one-file backup of every tool's storage).

## Hard rules

- **One file per tool, fully offline.** No CDNs, web fonts or external requests. Libraries are inlined (pdf.js with its worker as `<script type="text/plain" id="pdfWorkerSrc">`, pdf-lib, three.js). Copy them from an existing tool when a new one needs them. Never add a build step. One agreed exception: Folio loads Google Fonts on demand when online; its built-in and installed fonts must keep working offline, and font names are checked before they go into a URL.
- **Never break saved data.** Storage keys are listed in `README.md`. Do not rename a key without migrating the old one (see PaintMixer's `OLD_STORE`). Every `localStorage` read/write stays in `try/catch`.
- **Studio restore signal.** After a restore (or its undo) `index.html` writes `studio_restore`; each tool listens for that key only and reloads (Folio with files loaded stops saving and asks for a reload instead). Never reload on a tool's own keys: two open tabs would reload each other forever.
- **Imported files are untrusted.** Validate shape and keep only expected keys/types; ids that end up in HTML attributes must be sanitised. Prefer merge + Undo toast over `confirm()` for anything that replaces data.
- **Workshop calibration is user-facing truth.** Exposure maths (`2^(diff/2)` per Stouffer step), ink optics, gauge/mm values, pricing (`cost()` in PressQuote: unit × qty = net) and Preflight limits must not change without an explicit request and a check against known values.
- **PressQuote privacy.** Bought-in items (suppliers such as WIRmachenDRUCK or Alibaba) are internal: they may appear in the cost breakdown and on the job ticket, never in `layQuote`, `jobLine` or the e-mail text.
- Respect `prefers-reduced-motion`, keep `:focus-visible` outlines, label every control.

## Editing

- The files are large. Read by line range or grep; don't read the vendored library scripts. In PrintNest, Folio, PressQuote and Preflight the app code is the last `<script>`.
- Folio uses `THREE.ColorManagement.legacyMode=false`; keep it, or every colour renders too light.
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
- Preflight: open a PDF → plates per page, findings, overlays, click an ink for its plate view, Copy report. Test PDFs from the owner live outside the repo; copy one in as `_test_*.pdf` for a test and delete it afterwards.
- Studio home: Download backup, Restore from file, Undo.

Hard-reload (`?v=N`) after edits; the static server lets the browser cache pages. Self-checks are `console.assert` messages ending in "changed": filter the console by that word (not by the page URL). Console logs stay across page loads in the same tab, so an old message can look current; re-run the check in the page to be sure. When the browser pane is hidden, pdf.js and three.js stop drawing; ask the owner to show the pane, or test the pure functions directly. To look at a generated PDF, post its bytes to a tiny local server and render it with Python (`pymupdf`).
