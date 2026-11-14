# CLAUDE.md

Guidance for Claude when working on this folder. See `README.md` for what each tool does.

This folder is the GitHub repository [DX5536/LetterpressPrintTools](https://github.com/DX5536/LetterpressPrintTools) (branch `master`). Commit or push only when asked. The README is the public front page: keep it for users, not developers.

## Hard rules

- **One file per tool, fully offline.** No CDNs, web fonts, or external requests. One agreed exception: Folio loads Google Fonts on demand when online (cover text preview); its 4 built-in fonts must keep working offline, and font names are checked to `[A-Za-z0-9 ]` before they go into the URL. Libraries are inlined (PrintNest bundles pdf.js, its worker as `<script type="text/plain" id="pdfWorkerSrc">`, and pdf-lib). Never add a build step.
- **Never break saved data.** Storage keys are listed in `README.md`. Do not rename a key without migrating the old one (see PaintMixer's `OLD_STORE`). Every `localStorage` read/write stays in `try/catch`.
- **Studio restore signal.** After a restore (or its undo) `index.html` writes `studio_restore`; each tool listens for that key only and reloads (Folio with files loaded stops saving and asks for a reload instead). Never reload on a tool's own keys: two open tabs would reload each other forever.
- **Imported files are untrusted.** Validate shape and keep only expected keys/types; ids that end up in `onclick` attributes must be sanitised. Prefer merge + Undo toast over `confirm()` for anything that replaces data.
- **Workshop calibration is user-facing truth.** Exposure maths (`2^(diff/2)` per Stouffer step), ink optics, and gauge/mm values must not change without an explicit request and a check against known values.
- Respect `prefers-reduced-motion`, keep `:focus-visible` outlines, label every control.

## Editing

- The files are large. Read by line range or grep; don't read PrintNest's vendored scripts (lines ~7–67).
- PrintNest app code is the last `<script>` (starts around line 796). Folio's app code is also the last `<script>`; three.js, pdf.js and pdf-lib come before it.
- Folio uses `THREE.ColorManagement.legacyMode=false`; keep it, or every colour renders too light.
- Bumping a version: copy the file to the new name, then update the link in `index.html` and the table in `README.md`.
- Each tool header has a `.studio-home` link back to `index.html`; keep it when restyling.
- Each page also carries the author credit: `<meta name="author" content="DX5536">`, a comment with the repo URL in `<head>`, and a `.studio-gh` link (GitHub mark + "DX5536") at the right end of the header. Keep all three when restyling or adding a tool, so a downloaded copy always points back to the repo.
- Folio was first assembled from a source file plus the vendored libraries; that step is gone. Edit `Folio_v1.html` directly like the other tools.
- One colour per tool, shared by its Studio card (`--c` in `index.html`), its accent tokens and its tab icon: PrintNest #2fb592 / #3cc9a8, Guillotine #d99a2b / #E0A030, Folio #8b6ad8 / #a98bf0, PaintMixer #e5007e (CMYK set), Stouffer #3d6fd1 / #1045ab, PressQuote #7cb342 (text #3f6a12 light / #9ccc65 dark). Tab titles end in " · Letterpress Studio".

## Testing

`.claude/launch.json` defines a `static` server (`python -m http.server 8765`). Open each page, check the console for errors, and run the main flow:

- PrintNest: "Try a sample" → Order panel → Export PDF.
- Stouffer: enter an exposure + target/result steps → correction shows → Save entry → Load/Delete/Undo.
- PaintMixer: set a target → recipe appears → Weigh it out.
- Guillotine: change sheet/finished size → program updates → Run at machine.
- Folio: Try a sample → turn pages → each product type → Check panel → Order PDF; for a saddle booklet, the imposed PDF.
- PressQuote: change quantities and options → tiers and breakdown update → Save quote (gets Q-YYYY-NNN) → Quote PDF / Job ticket PDF (each must stay one page; text shrinks before a second page) → status chips → saved list Open/Copy/Delete/Undo. Its `cost()` is pure and has self-checks; keep unit × qty = net. **Bought-in items (suppliers) are internal: they may appear in the breakdown and on the job ticket, never in `layQuote`, `jobLine` or the e-mail text.**
- Studio home: Download backup, Restore from file, Undo.

Hard-reload (`?v=N`) after edits; the static server lets the browser cache pages. Self-checks are `console.assert` messages ending in "changed": filter the console by that word (not by the page URL) to see them.
