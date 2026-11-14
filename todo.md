# Letterpress Studio: tool ideas

Ideas for new tools and bigger improvements, roughly in order of value for the business. Each new tool follows the rules in `CLAUDE.md`.

## Done

- [x] **PressQuote** (tool 6): job pricing, one-page quote and job ticket PDFs, bought-in supplier items on the job ticket only, letterhead upload.
- [x] **Preflight** (tool 7): checks artwork PDFs before plates.

## Next tools

- [ ] **Plate ganging.** Place several jobs' artwork on one photopolymer plate (A4/A5/custom) with registration marks and one plate per colour, to cut plate costs. Hands plate sizes to PressQuote and the layout to Stouffer.
- [ ] **Stationery template maker.** Dielines for envelopes (C6, DL, C5, with liners), folded cards, tags, coasters, belly bands, wrap-around labels: bleed, score and cut lines, exported as PDF for designers and the die-maker.
- [ ] **Job board.** Orders through proof sent → approved → plate → printed → cut → delivered, with deadlines, client contact and a link to the right tool at each stage; overdue proofs stand out. Could read PressQuote's saved quotes (status "accepted").
- [ ] **Paper & stock inventory.** Sheets on hand per stock, gsm and size, cost per sheet, reorder alerts. PressQuote and the Guillotine Assistant could pull stocks and prices from it.
- [ ] **Impression & packing helper.** Packing thickness, impression depth per stock (cotton 300/600 g, duplex), roller height notes per press; a press log per job (make-ready time, ink used) that improves PressQuote's defaults over time.
- [ ] **Edge-painting & duplex preview.** Show a card edge-on with painted edges, duplex/triplex colour layers and envelope liners (could live in Folio as a new product type).
- [ ] **Ink usage & cost estimator.** Grams of ink per job from Preflight's coverage per colour, sheet count and stock; feeds PaintMixer batch size and PressQuote ink cost.

## Improvements to existing tools

- [ ] **Preflight:** read real spot colour names (Pantone) from the PDF's separation colour spaces; export proper vector separations for film; send the plate count straight into a new PressQuote quote.
- [ ] **PressQuote:** CSV export of saved quotes; quote in German and English; a client-facing "options" table (paper upgrades) on the quote.
- [ ] **PrintNest / Folio:** a light theme to match the other tools.
- [ ] **Studio home:** a short "what's new" note per tool version.
