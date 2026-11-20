# Letterpress Studio: UX, accessibility and design review

20 November 2026. All 12 pages were opened in Chrome at 1512 × 806, in light and dark mode. Each page had an automated check (labels, contrast, touch-target size, landmarks, headings, design tokens) and a hands-on walk-through: first as the shop owner, then as a client.

## How the tools fit together today

There are three generations of design:

| Group | Tools | Font | Corner radius | Light/dark |
|---|---|---|---|---|
| Studio system (newest) | CardPress, PressQuote, Dielines, Job board, Paper & stock, Impression | Segoe UI stack | 10 px | both, moon icon |
| Dark workspace | PrintNest, Folio | Segoe UI stack | own | **dark only, no toggle** |
| Own style | Guillotine (DM Mono, 7 px), PaintMixer (Avenir Next, 16 px), Stouffer (system font, 12 px, "Light" text button), Studio home (serif headline, red accent) | mixed | mixed | mixed |

Every tool has the Studio-home link and the GitHub link, a visible focus style and a reduced-motion rule. No page has unlabelled inputs, images without alt text, or horizontal scrolling at desktop width.

## Owner walk-through: what to improve

### Bugs or friction (fix first)

Items 1–7 were fixed on 20 November 2026. Correction to item 5: the home page and PressQuote play a short fade-in on load; it is not a scroll reveal. Only Stouffer hid its sections until you scrolled to them. The home fade-in is now faster (0.35 s, 25 ms apart), and Stouffer's scroll reveal is gone.
1. **CardPress: the bottom dock wraps onto two rows on desktop.** The background `<select>` picks up the global `width:100%` rule, so it sits on a row of its own even with 1500 px of room. Fix: `.dock select{width:auto}`.
2. **PrintNest: "Leave site?" after only trying the sample.** Loading the sample marks the page as unsaved. Only warn when the user's own files are loaded.
3. **Folio: the 3D view flashes black for about a second** when a side panel opens or closes, because the canvas resizes before the next frame is drawn. Render right after the resize.
4. **Folio: stale copy.** The "Ring binder cover" tile says "2–4 rings", but 2, 3, 4 and 6 holes are offered now.
5. **Studio home: tool cards only appear as you scroll** (a fade-in on scroll). On load the page shows one card and a large empty area; the same happens to the lower sections of PressQuote and Stouffer. Show the content straight away and keep motion for hover.
6. **Studio home backup grid:** an empty store says "0.0 KB" for some tools and "Nothing yet" for others. Use "Nothing yet" for anything under 10 bytes.
7. **PaintMixer: the header rearranges itself between Mix and Check artwork** (the logo moves to the centre and buttons disappear). The header says "v2" while the file is v6.

### Gaps in the working day
8. **(Done 20 November 2026: each now has "Try a sample" with Undo.)** **No examples in five places.** The Job board, Paper & stock, Impression, PrintNest Plates and PaintMixer Check artwork all open empty, with no "Try a sample" like PrintNest Sheet, Folio and CardPress have. A sample makes each tool understandable in 10 seconds.
9. **The PrintNest sample is a 128 × 137 cm poster sheet.** A letterpress shop thinks in SRA3 or A4 sheets of cards. Use a business-card or wedding-invitation sample.
10. **Mixed units:** the PrintNest order panel works in cm ("128 × 137 cm"), everything else in mm. Show mm, and cm only as the shop's order size.
11. **PrintNest Plates mode looks like another app:** no icon rail, a different panel style, and the main button ("Film PDF") inside the panel instead of the top bar where "Export PDF" sits in Sheet mode. Put the main export in the same top-right place in both modes.
12. **(Done 20 November 2026: "Open this job in" in the job form opens PressQuote, Folio or CardPress with `?job=<id>`. PressQuote opens the job's saved quote or a new one filled in, with Undo. Folio fills the order sheet. CardPress names the files and proof after the job.)** **Jobs don't carry over between tools.** Only PressQuote shares data. A Job board card could open CardPress or Folio with the client's name, and PressQuote with the job prefilled. This is the biggest time saver for the owner.

## Client walk-through: what to improve

13. **(Done 20 November 2026, with 14 and 15: a For clients row on the home page, a CardPress client mode, and plain-language help for impression depth and print processes.)** **The Studio home speaks to the printer, not the client.** "Stouffer", "PlateGang", "film" and "make-ready" mean nothing to a client. Add a short "For clients" row on top: *Design your business card* (CardPress) and *See your menu in 3D* (Folio).
14. **CardPress's main button is "Plate files PDF"**, which is shop output. For a client the next step is "Save image" or "Send to the printer". Make the primary button depend on who uses it, or add a simple client mode that hides plates, die notes and impression depth.
15. **Jargon without help:** Kiss/Light/Deep, Duplex, Deboss/Emboss, "in register". Folio has a help (?) button; CardPress has none. One sentence of help next to each group would do, for example "Deep: the letters are pressed in so you can feel them."
16. **Folio's empty-state text is printed on top of the leather cover** and is hard to read. Put it on a card or panel behind the text.
17. **The card is small on a big screen** in CardPress: the default camera leaves most of the stage empty. Zoom so the card fills about 60 % of the stage width.

## Accessibility

18. **Contrast below WCAG AA (4.5:1) for small text:**
    - PrintNest secondary text: 4.0–4.45.
    - Guillotine hints in dark mode: 3.3–3.7.
    - PaintMixer labels in dark mode: 3.0–3.4.
    - Guillotine run mode: the big "↑ gauge" line is dim grey on black.
    - Raising `--tx3` (the muted text colour) in those tools fixes most of these.
19. **Touch targets under 24 px:**
    - CardPress italic/bold toggles and slider labels.
    - Guillotine "on" switches.
    - Stouffer "Timer" buttons.
    - Job board stage chips.
    - PressQuote finishing checkboxes.

    Give them 28–32 px of tap area: on the press floor, gloves and inky fingers are normal.
20. **No `<h1>` in 9 of 12 tools.** Screen-reader users jump by headings. Make the tool name in the header the h1, and keep the section titles as h2/h3.
21. **Landmarks:** Impression has no `<main>`; the Job board and Paper & stock have no main region around their content. Wrap the work area in `<main>`.
22. **Dialogs (Job board, Impression, Paper & stock) are proper modal `<dialog>`s** with a focused first field: good. On dark mode the backdrop (35 % black) barely separates the dialog; use 55 %.

## One design language for all tools

Adopt the newest Studio system (CardPress, PressQuote and the rest) everywhere and keep only each tool's accent colour as its identity:

- **Tokens:** `--bg --panel --panel2 --line --line2 --tx --tx2 --tx3 --ac --actx --acsoft --warn --r:10px --font` (Segoe UI stack), in light and dark, with the same values in every file. Guillotine keeps DM Mono for numbers only (`font-variant-numeric` or `.num`), not for the whole UI.
- **Header pattern:** home grid icon · two-tone tool name (h1) · subtitle · spacer · quiet secondary buttons · one accent primary button · moon/sun icon · GitHub. The same order in all 11 tools, with no version pills in the header (versions live in README).
- **Theme:** every tool offers light and dark through the same icon and one shared key (`studio_theme`), so switching once switches the whole studio. PrintNest and Folio need a light theme; their 3D/preview stages may stay dark.
- **Components:** one button set (`.btn`, `.btn.pri`, `.btn.q`, `.ib`), one segmented control (`.seg`), one warning box (`.warn`), one toast at the bottom centre, one empty state with "Try a sample".
- **Motion:** hover and press only. No content hidden behind scroll animations.

**Done on 20 November 2026:**
- One theme key for the whole studio.
- Light and dark in every tool: PrintNest and Folio now have a light theme and the studio's theme button.
- The studio font everywhere: Guillotine keeps tabular figures, PaintMixer drops Avenir.
- Aligned corner radius.
- One `<h1>` per page.
- No version badges.

**Still to do:**
- The older tools' button and segmented-control markup.
- Stouffer's tab-style header.
- Guillotine's three-way theme button (auto, light, dark), where the other tools switch between light and dark.

Suggested order: items 1–7 (small fixes), then the shared tokens and header (design language), then samples (8–9), then the client entry points (13–15), then the shared job hand-off (12).
