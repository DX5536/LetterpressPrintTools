# Letterpress Studio: tool ideas

Ideas for new tools and bigger improvements, roughly in order of value for the business. Each new tool follows the rules in `CLAUDE.md`.

## Done

- [x] **PressQuote** (tool 7): job pricing, one-page quote and job ticket PDFs, bought-in supplier items on the job ticket only, letterhead upload.
- [x] **Preflight**: checks artwork PDFs before plates (now PaintMixer's Check artwork).
- [x] **PlateGang**: plate ganging with film PDF export (now PrintNest's Plates mode).
- [x] **Dielines** (tool 8): stationery templates (envelopes, liners, folded cards, tags, coasters, belly bands, business cards, wrap-around and tapered labels, tickets with stub and perforation) as design and die-maker PDFs plus SVG.
- [x] **CardPress** (tool 4): letterpress business cards in 3D on cotton papers, ink/foil/blind/emboss, transparent ink on dark paper, plate PDF.
- [x] **Folio:** blind emboss/deboss and stamped-foil relief, letterpress impression on pages, 2/3/4/6 holes, large metal rings + mechanism, silver/gold corner protectors.
- [x] **Dielines:** 3D fold preview for boxes; business-card boxes hold 100 cards by default.
- [x] **Dielines:** boxes (tuck, drawer, lid & base, pillow) by inside/outside size and board, 12 die-cut business card shapes with windows, supplier spec, offset spikes fixed.
- [x] **Studio:** UX review (docs/ux-review.md), one design language and shared theme, light theme for PrintNest and Folio, "Try a sample" in Job board, Paper & stock, Impression, PrintNest Plates and Check artwork.
- [x] **CardPress:** back side editing, deboss/emboss naming and raised ink/foil, emboss recess and thin-paper ghost on the other side, relief clash check, Folio foil range, holo foil follows the impression, foil-edge reflections, custom paper colour (L*a*b*), scanned cotton texture, die notes in the plate PDF.
- [x] **CardPress:** orbit view, R3–R13 corners, custom size, PDF import (colours → plates), edge paint/foil, light-foil warning, phone layout; Folio book-like covers and speed fixes.
- [x] **Folio:** physically based holographic foils (grating equation per light, after holospot).
- [x] **Merged:** PlateGang into PrintNest (Plates mode), Preflight into PaintMixer (Check artwork), plus ink usage & cost per colour with Mix to the mixer.
- [x] **Impression** (tool 11): packing from a known kiss setting, plate height against type high, press log that updates PressQuote's make-ready, waste, speed and spoilage.
- [x] **Paper & stock** (tool 10): sheets on hand, cost per sheet, stock value, use/receive/count log, reorder list.
- [x] **Job board** (tool 9): orders from proof to delivery, overdue and proof alerts, accepted quotes from PressQuote.
- [x] **Folio:** folded leaflets in 8 fold types (Falzarten) and spiral/wire binding (3:1, 2:1).
- [x] **CardPress:** duplex (second colour on the back) and triplex (coloured core) boards, shown as stripes on an unpainted edge, plus an Edge view button.
- [x] **Folio:** pages of saddle-stitched and perfect-bound booklets curve up out of the gutter when the book is open (more for glued spines), flat when shut.

## Next tools

- [ ] **Envelope liner preview.** Show an envelope with its liner in 3D (Dielines already draws liner templates; could live in Folio as a new product type).

## Improvements to existing tools

- [ ] **CardPress:** Google Fonts like Folio; send the card (stock, plates, quantity) straight into a PressQuote quote; ink and foil warnings against a duplex back's own colour.

- [ ] **PaintMixer Check artwork:** read real spot colour names (Pantone) from the PDF's separation colour spaces; export proper vector separations for film; send the plate count and ink cost straight into a new PressQuote quote.
- [ ] **PressQuote:** CSV export of saved quotes; quote in German and English; a client-facing "options" table (paper upgrades) on the quote.
- [ ] **Studio home:** a short "what's new" note per tool version.
- [ ] **Dielines:** a sheet layout that repeats one template for the die.
- [ ] **Job board:** print a job ticket from a card (PressQuote already makes one from the quote); CSV export of delivered jobs.
- [ ] **Paper & stock → PressQuote / Guillotine:** pick a paper from the inventory to fill stock name, sheet size and sheet price; take the sheets used off the stock when a job moves to Printing on the Job board.
