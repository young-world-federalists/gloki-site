---
name: Global Democracy Initiative
description: One figure, one person. An Isotype page that counts real people on white, with ink pictograms, a blue for people who have been vouched in, one hue for each kind of person who takes part, and one ink band where the page states its aim.
colors:
  paper: "#ffffff"
  field: "#f1f5fb"
  ink: "#111418"
  ink-soft: "#3b424b"
  ink-hover: "#2a3038"
  rule: "#d5dae1"
  edge: "#7a828c"
  placeholder: "#5b636d"
  brand-blue: "#3b82f6"
  blue-text: "#1d4ed8"
  builder-green: "#17995f"
  carrier-ochre: "#b97a08"
  vermilion: "#e0412b"
  vermilion-text: "#b42318"
  vermilion-wash: "#fff5f3"
  counterfeit-grey: "#7c848e"
typography:
  display:
    fontFamily: "Jost, Jost Fallback, Jost Fallback Android, sans-serif"
    fontSize: "clamp(2rem, 1.25rem + 3.4vw, 3.75rem)"
    fontWeight: 600
    lineHeight: 1.06
    letterSpacing: "-0.012em"
  display-wide:
    fontFamily: "Jost, Jost Fallback, Jost Fallback Android, sans-serif"
    fontSize: "clamp(3.25rem, 6vw, 4.5rem)"
    fontWeight: 600
    lineHeight: 1.02
    letterSpacing: "-0.018em"
  display-doc:
    fontFamily: "Jost, Jost Fallback, Jost Fallback Android, sans-serif"
    fontSize: "clamp(1.9rem, 1.3rem + 2.4vw, 2.9rem)"
    fontWeight: 600
    lineHeight: 1.06
    letterSpacing: "-0.012em"
  statement:
    fontFamily: "Jost, Jost Fallback, Jost Fallback Android, sans-serif"
    fontSize: "clamp(2.1rem, 1.1rem + 4.6vw, 5rem)"
    fontWeight: 600
    lineHeight: 1.02
    letterSpacing: "-0.018em"
  headline:
    fontFamily: "Jost, Jost Fallback, Jost Fallback Android, sans-serif"
    fontSize: "clamp(1.55rem, 1.15rem + 1.7vw, 2.35rem)"
    fontWeight: 600
    lineHeight: 1.12
    letterSpacing: "-0.008em"
  title:
    fontFamily: "Jost, Jost Fallback, Jost Fallback Android, sans-serif"
    fontSize: "1.3rem"
    fontWeight: 600
    lineHeight: 1.2
  caption:
    fontFamily: "Jost, Jost Fallback, Jost Fallback Android, sans-serif"
    fontSize: "1.05rem"
    fontWeight: 500
    lineHeight: 1.3
  label:
    fontFamily: "Jost, Jost Fallback, Jost Fallback Android, sans-serif"
    fontSize: "1.05rem"
    fontWeight: 600
    lineHeight: 1
  lead:
    fontFamily: "Atkinson Hyperlegible, Atkinson Fallback, Atkinson Fallback Android, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 400
    lineHeight: 1.6
  body:
    fontFamily: "Atkinson Hyperlegible, Atkinson Fallback, Atkinson Fallback Android, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  body-strong:
    fontFamily: "Atkinson Hyperlegible, Atkinson Fallback, Atkinson Fallback Android, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 700
    lineHeight: 1.6
  small:
    fontFamily: "Atkinson Hyperlegible, Atkinson Fallback, Atkinson Fallback Android, sans-serif"
    fontSize: "0.95rem"
    fontWeight: 400
    lineHeight: 1.6
  code:
    fontFamily: "ui-monospace, SFMono-Regular, SF Mono, Menlo, Consolas, Liberation Mono, DejaVu Sans Mono, monospace"
    fontSize: "0.9rem"
    fontWeight: 400
    lineHeight: 1.7
rounded:
  focus: "2px"
  sm: "3px"
  md: "6px"
  pill: "999px"
spacing:
  gutter: "1rem"
  gutter-wide: "1.5rem"
  stack: "1rem"
  section: "clamp(3rem, 2rem + 4vw, 5rem)"
components:
  button-primary:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    typography: "{typography.label}"
    rounded: "{rounded.md}"
    padding: "0 1.4rem"
    height: "48px"
  button-primary-hover:
    backgroundColor: "{colors.ink-hover}"
    textColor: "{colors.paper}"
  button-primary-pressed:
    backgroundColor: "{colors.ink-soft}"
    textColor: "{colors.paper}"
  nav-link:
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "0 0.7rem"
    height: "44px"
  nav-link-hover:
    backgroundColor: "{colors.field}"
  nav-join:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    rounded: "{rounded.md}"
    padding: "0 0.7rem"
    height: "44px"
  input-email:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.md}"
    padding: "0.6rem 0.8rem"
    height: "48px"
  way-chip:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.pill}"
    padding: "0.35rem 0.8rem 0.35rem 0.6rem"
    height: "44px"
  way-chip-selected:
    backgroundColor: "{colors.field}"
    textColor: "{colors.ink}"
  way-tile-phone:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.small}"
    rounded: "{rounded.md}"
    padding: "0.35rem 0.5rem 0.4rem"
  ink-band:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    typography: "{typography.statement}"
  here-tag:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    rounded: "{rounded.sm}"
    padding: "0.25rem 0.5rem"
  status-board:
    backgroundColor: "{colors.field}"
    textColor: "{colors.ink}"
    padding: "{spacing.section} 0"
  rule-box:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "1.25rem 1.25rem 1rem"
  warn-note:
    backgroundColor: "{colors.vermilion-wash}"
    textColor: "{colors.ink}"
    padding: "1rem 1.1rem"
  code-block:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    typography: "{typography.code}"
    rounded: "{rounded.md}"
    padding: "0.8rem 1rem"
  code-inline:
    backgroundColor: "{colors.field}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
  link:
    textColor: "{colors.blue-text}"
  not-yet:
    textColor: "{colors.vermilion-text}"
    typography: "{typography.body-strong}"
---

# Design System: Global Democracy Initiative

This file describes the site as built on 22 December 2026, after the design review of 21 December and a second review round the next day. Four
things in it are new and wait for the owner: each is marked "21 Dec 2026, proposed, awaiting the
owner's yes".

## Overview

**Creative North Star: "One Figure, One Person"**

The page counts people the way Isotype did. One pictogram is one real person, and the way a newcomer gets in (the aim: four people who know them vouch) is drawn rather than explained. Everything else is a chart sheet around those figures: a white ground, ink type, ink rules that open sections and items on an even rhythm, and one tinted field for the status board. The system is flat by conviction. Colour is spent only where it carries meaning: blue fills people who are in, green and ochre tell builders and node carriers from members, vermilion marks what is not yet true.

Once, on the home page, the sheet turns over: one band of ink with white type and a crowd of white figures states the aim. It is the page's one loud moment.

Density is low and reading-first. The reader may be on a cheap phone, reading English as a second language, so body text is large (17px), set in a typeface designed for legibility, and held to a short measure. Headings are geometric and confident in the Futura lineage; they speak, the body reads. The world refuses two neighbours by name: the glowing node network and gradients of a crypto page, and the cream, serif, stock-photo NGO brochure.

The person pictogram is the system's one signature. It is the hero, the crowd in the ink band, the steps of the road, the status-board figures, the marker in the sign-up form, and the avatar in the team list. Its fill state is a grammar, not decoration.

**Key Characteristics:**
- White ground, ink pictograms, flat colour only; no shadows, no gradients.
- One person pictogram (round head, tapered body, no face) reused everywhere.
- Brand blue fills figures and graphics; a darker blue carries every blue word.
- Vermilion means "not yet", in the same two-tone split.
- Jost for headings and controls, Atkinson Hyperlegible for all reading.
- Ink rules like a chart sheet: 2px opens a section, 1px opens an item.
- Light only. There is no dark theme (`color-scheme: only light`), because a forced dark theme would erase the ink figures. Windows high contrast (forced colours) is supported.

## Colors

A near-monochrome ink-on-white sheet with one meaningful blue and one warning vermilion, each split into a graphics tone and a darker text tone, plus two figure hues for kinds of people. Every colour is a custom property in `:root` of `style.css`; no rule outside `:root` writes a colour value of its own (the forced-colours rules name system colours).

### Primary
- **Vouched Blue** (brand-blue): fills the figures of people who have been vouched in, the links that join a newcomer to its four vouchers, the team avatars, and the figure inside a selected sign-up choice. It is a graphics colour only (3.68:1 on white, 5.0:1 on ink); it never sets text, and white text never sits on it. This blue is fixed by the brand.
- **Word Blue** (blue-text): every blue word: links, the focus ring, text selection (white text on Word Blue), `accent-color` and the caret (6.7:1 on white, 6.1:1 on the field). It does not pass on ink (2.8:1), so the ink band has no links.

### Kinds of people (1 Dec 2026)
- **Builder Green** (builder-green): fills the figures that stand for people who build on Gloki: the figure in the "Build digital democracy" sign-up choice and the row of eight figures above that way to take part (3.7:1 on white, 3.3:1 on the field).
- **Carrier Ochre** (carrier-ochre): the same for people who carry the network by hosting a node (3.6:1 on white, 3.3:1 on the field).
- Members keep Vouched Blue. Green and ochre are graphics colours only and have no words tone: no text is set in them.

### Secondary
- **Not-Yet Vermilion** (vermilion): the graphics tone for "not yet": the 1px rule on the left of a warning note, and the start colour of the newcomer before it turns blue.
- **Not-Yet Words** (vermilion-text): the "Not yet:" lead-in on status items and the bold opener of a warning note (6.6:1 on white). It is also the form's error colour: the border of a wrong email field, its message, and the border of the error panel.
- **Warning Wash** (vermilion-wash): the faint ground behind a warning note, a wrong email field and the form's error panel.

### Neutral
- **Paper** (paper): the page ground, the ground of controls, the rule box and a code block, and the type and figures on the ink band.
- **Chart Field** (field): the cool tint behind the status board, the hover ground of nav links, the ground of a selected sign-up choice, of inline code and of the form's own messages.
- **Ink** (ink): headings, body text, solid figures, section and item rules, control borders, the primary button, the nav "Join" button, the ground of the ink band and of the "We are here" tag.
- **Soft Ink** (ink-soft): secondary text: the line under the headline, the hero's status line, "last updated" lines, status words under a step or a card, fine print, figure captions on the builder page, the footer (10.2:1 on white). Also the pressed ground of an ink button.
- **Pressed Ink** (ink-hover): hover ground of ink buttons.
- **Hairline** (rule): light separators between rows inside an item or a list, the line under the header, and the pressed ground of a nav link or a sign-up choice. Never a section divider.
- **Edge Grey** (edge, 21 Dec 2026): the 1px border of a sign-up choice at rest, where the hairline was too faint to read as a control (3.9:1 on white). Nowhere else.
- **Placeholder Grey** (placeholder): the example address inside the email field (6.1:1). Nowhere else.
- **Counterfeit Grey** (counterfeit-grey): solid figure copies that stand for fake accounts in the story count. Nowhere else.

The mark (`assets/gdi-mark.svg`, Eston's decision 26 Oct 2026, route B in `docs/brand/2026-10-26/`) is the 2022 GDI network figure redrawn in the page's two colours: seven ink nodes and links in their 2022 positions, plus one brand-blue newcomer where two of the 2022 links cross, so it sits between two linked pairs with four links, the page's vouching rule. The header and the favicon use their own masters (`assets/gdi-icon-32.svg`, `assets/gdi-icon-16.svg`); at 16px the icon is only the newcomer and its four. The mark uses no colour outside the page palette.

### Named Rules
**The Two-Tone Rule.** Every hue has a graphics tone and a words tone. Brand blue (#3b82f6) and vermilion (#e0412b) fill shapes and lines; text in those hues uses #1d4ed8 and #b42318. No text sits in brand blue, and no text sits on it.

**The Blue Means In Rule.** A blue figure is a person who is in, or you choosing to be. Never use blue to decorate, to tint a section, or to colour a heading.

**The Kinds of People Rule.** (1 Dec 2026, proposed after Ouri asked for more colour.) Where the page sorts people by how they take part, each kind has one hue: members blue, builders green, carriers ochre. The hue fills or outlines figures and nothing else: no coloured rules, grounds, headings, icons or links. It appears in two approved places, the sign-up choices and "Three ways to take part", always beside the words that name the kind. A third place for ochre is built and waits (21 Dec 2026, proposed, awaiting the owner's yes): the host figures under "Host a node" on the builder page, where a solid ochre figure is a host today and an outlined one is a planned host. The hero, the team and advisors, the status board, the ink band and the road stay as they are. Add a fourth hue only for a fourth kind of person.

**The Counterfeit Grey Rule.** Grey (#7c848e) solid figures exist only to show fake accounts in a count. No status uses grey; a grey figure must never be read as a status.

**The One Band Rule.** (21 Dec 2026, proposed, awaiting the owner's yes.) Ink as a ground appears once on the whole site: the aim band on the home page (`#aim`). It holds a heading, one paragraph and a crowd of paper figures, with the hero's five in blue among them. The crowd has no unit: it is everyone, not a count, so nobody can read a number of members into it. No links and no blue words on the band. Do not add a second band, and do not put one on another page.

## Typography

**Display Font:** Jost, self-hosted at 500 and 600.
**Body Font:** Atkinson Hyperlegible, self-hosted at 400 and 700.

Each stack is the web font, then two fallback faces, then the system sans: Arial (Windows, Apple devices and, as Liberation Sans, Linux) and Roboto (Android), each resized with `size-adjust` and the web font's own ascent and descent, so words keep their place when the web font arrives. Eight fallback faces in all, declared in `style.css`. Jost 600 and Atkinson 400 are preloaded on every page.

**Character:** A geometric Futura-lineage voice for what the page says aloud, paired with a typeface built for low-vision legibility for everything the reader has to read. The pairing is the Isotype pairing restated for a phone.

### Hierarchy
- **Display** (Jost 600, fluid 2rem to 3.75rem, 1.06): the single h1 of the home page on phones and tablets. Balanced wrapping, slight negative tracking.
- **Display, wide** (Jost 600, fluid 3.25rem to 4.5rem, 1.02): the same h1 from 56rem, where it spans both hero columns.
- **Display (doc pages)** (Jost 600, fluid 1.9rem to 2.9rem, 1.06): the h1 of the builder, imprint, privacy, confirmed and not-found pages.
- **Statement** (Jost 600, fluid 2.1rem to 5rem, 1.02): the heading on the ink band. Used once.
- **Headline** (Jost 600, fluid 1.55rem to 2.35rem, 1.12): section h2s. The closing line before the footer is a larger headline (fluid 1.8rem to 3.1rem, 1.06). On the legal pages h2s are 1.3rem, on the confirmed page 1.3rem to 1.7rem, each under a 1px ink rule.
- **Title** (Jost 600, 1.3rem, 1.2): h3s: the steps of the road, the parts we are building, the ways to take part, the co-leads, the rule box. The beta's three steps and the dated history entries use the same style. Status-board group titles are 1.5rem. A title is never lighter than the bold text under it.
- **Caption** (Jost 500, 1.05rem, 1.3; 1.3rem from 40rem; 1.5rem from 56rem): the hero figure caption. The figure speaks in the display voice.
- **Label** (Jost 600, 1.05rem, 1): buttons. Nav links use Jost 500 at body size. Row labels on the builder page's facts sheet and on the short pages are Jost 600 at body size; contents links and onward links are Jost 500. The name in the header is Jost 600 at 1.05rem, and 0.85rem on two lines below 40rem. The "We are here" tag is Jost 600 at 0.95rem.
- **Lead** (Atkinson 400, 1.125rem, 1.6): section lead paragraphs. On the ink band the lead is fluid, 1.125rem to 1.375rem at 1.5.
- **Body** (Atkinson 400, 1.0625rem, 1.6): all reading text, held to a 38rem measure. The line under the headline is body size at 1.4 (1.25rem from 56rem) in Soft Ink.
- **Body strong** (Atkinson 700): bold lead-ins that name a status item, a fact or a person's org; form labels and the fieldset legend; advisors' names.
- **Small** (Atkinson 400, 0.95rem, 1.6): the board's key, status words under a step or a card, fine print, "how" lines in the builder plan, diagram captions, the footer, the label of a sign-up tile on phones.
- **Code** (the device's own monospace, 0.9rem at 1.7 in a block, 0.9em inline): see Components. No font file is loaded for it.

### Named Rules
**The Speak and Read Rule.** Jost is for headings, nav, buttons, labels, the figure caption and the "We are here" tag. Anything a reader must read in sentences is Atkinson Hyperlegible. Never set a paragraph in Jost. Code is the one third voice, for text the reader types (21 Dec 2026, proposed, awaiting the owner's yes).

**The No-Caps Rule.** No uppercase labels, no letter-spaced kickers, no eyebrows above headings. A heading starts the section by itself.

## Layout

A single centred column with a 72rem maximum and a 1rem side gutter that widens to 1.5rem from 40rem. Prose (paragraphs and lists) is held to a 38rem measure; the rule box widens to 44rem and the builder page's sheets, code blocks and lists to 46rem. Sections stack on an even vertical rhythm (the fluid `section` padding, 3rem to 5rem; below 40rem it is 2.25rem to 3.25rem, and the gaps between things that repeat inside a section are a step smaller, so a phone reader scrolls less and nothing is hidden), so the page reads like ruled chart sheets: 2px ink opens a section, 1px ink opens an item inside it, and a hairline separates rows inside an item.

**Home page order:** the hero; the problem story; the aim (`#aim`: the ink band, then the road from here in four steps); what we're building; three ways to take part; "Use it today" (`#beta`); the status board (`#works`); who we are (`#who`, with the advisors and the dated history `#history`); one closing line with a Join button; the dithered crowd; the footer.

**Hero.** Built 360px first. On a phone the order is: h1, one line that says what we want, a small figure block with its caption beside it, one quiet status line across the full width ("In test. Open in an early version." with the half figure), the door, then the sign-up form. The door's button ends inside the first screen of a 360 by 640 phone (its bottom edge is at 592px); the form starts below that screen (25 Dec 2026). From 56rem the h1 spans both columns; below it the line, the door and the form stand on the left and the figure block on the right (about 1.1 : 1, 3.5rem apart), starting level with the line and running off the right edge of the sheet. From 72rem, where the sheet stops growing, the block moves sideways by at most half a figure's step, so the screen edge always cuts through a figure and never falls in the gap between two (22 Dec 2026). "Open Gloki" ends at 488px at 1280 by 800, and the email field is on that screen; Join is not (907px).

**The road.** Four steps, each a crowd of status figures above a title, a status line and one short text. On phones the steps stack. From 56rem they are four columns that share their rows, so titles and status lines sit level; each crowd is larger than the last and all stand on one baseline, with the heading in the open space above the first three. The heading and its lead stand above the steps' boxes, so a link in the lead can be clicked. From 56rem to 64rem the titles are a size down (1.1rem), so none takes three lines.

**Other grids.** The three parts we are building, the three ways to take part and the facts under "Who we are" go three-up at 56rem; the beta's three steps at 40rem. The status board is two balanced columns from 56rem: what is true today on the left (Live, the rule box, In test), what is not yet on the right (Planned, Research). The beta's warning stands beside its facts from 64rem. The team list goes two-up at 40rem and the advisors three-up at 56rem. The globe stands beside the story from 44rem and is not shown below that.

**The builder page** opens with a facts sheet (2px ink top, hairline rows, Jost 600 labels) and a contents row. From 70rem the contents sit in a 13rem second column and stay in view. Below 70rem each section ends with a "Back to the contents" link, right-aligned in the space that already separates two sections (22 Dec 2026). Each h2 there opens with the 1px ink rule.

**Short pages** (confirmed, not found, imprint) fill the screen, so the footer stands at the bottom. The legal and confirmed pages read as documents: smaller headings, ruled rows of label and answer (`.rows`, the label beside its answer from 40rem), and a ruled list of the two or three places to go next (`.onward`, each a full-width 48px target).

Every standalone interactive target is at least 44px tall (buttons, the email field and onward links 48px). Inline prose links fall under the WCAG 2.5.8 inline exception and keep their text height. No page scrolls sideways at 320px, at 200% text, or with the WCAG text-spacing values; long words and the email address may break.

## Elevation & Depth

The system is flat. There are no shadows anywhere, at rest or on hover. Depth is conveyed only by ground tone (the Chart Field behind the status board against Paper, and the one ink band), by rules, and by 2px ink borders that enclose something the reader must act on or keep (the email field, the rule box, the form's messages, the address to pass on).

### Named Rules
**The Flat Sheet Rule.** No box-shadow, no gradient, no glow, no blur. If something needs to stand out, give it an ink border or the field tint.

**The Dither Rule.** (26 Nov 2026.) Pictures may carry tone, but only as a 1-bit ordered dither in ink on the page ground: every pixel is ink or nothing. They are drawn small and shown at whole multiples with `image-rendering: pixelated`, so each dot stays a square. There are two: the globe beside the story (240px, shown from 44rem), and the crowd of figures that stands on the footer rule of the home, confirmed and not-found pages (1x at every width since 22 Dec 2026: at 2x its figures were the largest on the page, larger than the hero's). Both come from `docs/brand/2026-11-26-dither/make.py`; change them there, not in an image editor. No photographs, no smooth gradients, no colour in a dithered picture.

## Shapes

Corners are gently rounded at one radius (6px) for buttons, nav links, the email field, the rule box, code blocks and the sign-up tiles on phones; sign-up choices from 30rem are full pills. Inline code and the "We are here" tag round at 3px, the focus ring at 2px. Rules are straight: 2px ink opens a section, the builder page's facts sheet, each group of its plan and each of its three endings; 1px ink opens an item (a part, a way, a step, a board group, a history entry, a builder-page h2) and the footer; 1px hairline grey separates rows; 2px ink borders the rule box and the email field.

The recurring silhouette is the person pictogram: a 20 by 40 unit figure with a round head (radius 4.6), a tapered body, arms held slightly out, two legs, no face. It is defined once as the SVG symbol `#person` and reused at every size.

### Status figures
Its fill state is the status grammar. Each state is one symbol in the page sprite, drawn in `currentColor`, so a figure takes the colour of the words beside it. Outlines are drawn inside the silhouette (a 3-unit stroke clipped to the shape, so 1.5 units show), and every state has the same outer edge.

- **Solid** (`#s-live`): live. Works now.
- **Half** (`#s-test`): in test. The outline, with the left half filled: a vertical split from head to foot.
- **Outline** (`#s-planned`): planned.
- **Dashed outline** (`#s-research`): research. Since 22 Dec 2026 it is its own drawing: a 1.7-unit dashed line just inside the outer edge, with no slits between the arms and the body or between the legs, mirrored left and right. Two dashed lines side by side broke into specks at 12px.

One definition, used everywhere a status is shown: the hero's status line, the road, the cards under "What we're building", the board's key and every board row, and the builder page's plan and host section. At small sizes a status figure is 12 by 24px (10 by 20 in the hero line on phones, 14 by 28 on the builder page).

**"The aim" is a label, not a status** (21 Dec 2026, proposed, awaiting the owner's yes). A step of the road that the status board does not cover (steps 3 and 4) says "The aim" with no status figure beside the words; only its crowd is drawn dashed, as people who are not there yet. It never says Research, Planned or any other board word, and its text also starts with "The aim:", so a cropped picture of one step is still true. On `vision.html` the label is the same. Status words on the road only repeat the board: step 1 "In test", step 2 "Planned". When a board row changes, change the road too.

In the hero, figures stand in rows of thirteen on a 24-unit pitch and a 56-unit row step; links between figures are lines (2px brand blue with round caps). Phones show seven whole figures of each row: the picture is cut at the sides, never scaled down further.

### Named Rules
**The People and Things Rule.** (26 Nov 2026, replaces the One Glyph Rule.) A person is always the person pictogram: status figure, sign-up marker, team avatar, crowd and diagram reuse that one symbol, and nothing else stands for a person. Things (a key, a node, a record, a radio, a ballot, a link, and the checks other tools use) are drawn as object icons: a 24-unit box, a 2-unit ink stroke with round caps and joins, no fill, defined as `#i-…` symbols in the sprite. Icons name a thing beside its words; they never carry status and never take colour. No icon library, no second figure drawing, no faces.

**The Four States Rule.** Status is shown by how a figure is filled, never by a new colour. Solid, half, outline, dashed: four states, in that order, always with a word beside them.

**The One Sprite Rule.** (21 Dec 2026.) The sprite, the header and the footer are the same on every page. `index.html` holds the master copy and `docs/tools/sync-shared.py` writes it into the other pages. A new symbol goes into the home page's sprite first.

## Components

### Buttons
Plain, dark and certain: an ink slab with white type.
- **Shape:** gently rounded (6px).
- **Primary:** Ink ground, white Jost 600 label at 1.05rem, 48px tall, 1.4rem side padding. Used for "Open Gloki" in the door, and for "Join the waitlist" in the form and at the close; the nav "Join" is the same treatment at 44px.
- **Hover / Pressed / Focus:** the ground goes to Pressed Ink on hover and to Soft Ink while pressed, so a slow phone answers a tap at once; focus shows the shared 3px Word Blue outline at a 3px offset. While the form sends, a small spinner stands in the button's side room and the button keeps its width.
- No secondary button. A second action is a bold text link ("How it works and what is open") with a 44px target.

### The door
(25 Dec 2026.) The way into the app, in the hero above the sign-up form: one body line with a bold opener, the primary button "Open Gloki", and two fine lines. No box and no colour of its own. It is one block in `index.html`, from `DOOR:START` to `DOOR:END`; take the block out and the hero closes up by itself. Below 56rem the form's heading "Join the waitlist" shows only while the door stands above it.

### Sign-up choices
- **From 30rem:** full pills on one or two rows. Paper ground, 1px Edge Grey border, a small outline figure as the marker, drawn in the hue of its kind of person (blue, green, ochre), body text label, 44px tall. The native checkbox sits invisibly over the whole choice.
- **Phones (below 30rem):** three tiles side by side, the figure above its words, 6px radius, Small type, so the three take one row and Join stays on the first screen. With large text they wrap to one per row. Each tile shows its checkbox in the free top corner (22 Dec 2026): an 18px Paper box with a 2px Ink border and a 3px radius, which turns Ink with a Paper tick when chosen, so a tile reads as a choice before it is tapped. It adds no height. In forced colours it is the system's own checkbox.
- **State:** selected turns the border Ink, the ground Chart Field, and fills the figure in its hue. Hover (where there is one) turns the border Ink. Keyboard focus draws the 3px Word Blue outline around the choice.
- A link elsewhere can tick a choice: "Join as a builder" on the home page, and `./?way=build#join`, `./?way=node#join` or `./?way=member#join` from another page.

### The ink band
(21 Dec 2026, proposed, awaiting the owner's yes. See the One Band Rule.) Full width, Ink ground, section padding above, the Statement heading (up to 62rem wide) and one lead paragraph (34rem) in Paper, then a crowd of Paper figures that runs off both sides and off the bottom: 157px tall on phones, 220px from 40rem, 283px from 56rem. Five figures in the middle are Vouched Blue with four blue links, the hero's five. In forced colours the band takes a border and the system's own colours.

### The road
(21 Dec 2026, built with the ink band and waiting for the same yes, with its "We are here" tag.) Under the band, on Paper. Each step: a crowd of status figures standing on a 1px ink line (5, then 10, 20 and 40 figures at every width since 22 Dec 2026: a quarter row, half a row, one row and two rows on a phone; the pictures show the order of the steps, not real numbers, and a line under them says so), a Title that starts with the step's number, a status line (the small figure and its word in Small, Soft Ink), and one text of at most 25 words (step 2 has 45 since 25 Dec 2026, because it also says what is open today). Step 1's five figures are linked by four blue arcs. The step that is in test today carries the **"We are here" tag**: Ink ground, Paper Jost 600 at 0.95rem, 3px radius, once on the page. Two bold links under the road lead to `vision.html` and to the waitlist form.

### The vision page
(21 Dec 2026, proposed with the ink band and the road, awaiting the owner's yes.) `vision.html` is the document behind the band: Paper only, no ink ground. Each part opens under a 2px ink rule; from 64rem its heading stands in a margin column, on one baseline with the first line of its text, and the text keeps the 38rem measure. Four devices are its own:
- **The aim sentence** is set once in Jost 500 at a size between Title and Headline. It is the one sentence the site lets Jost carry (see the Speak and Read Rule), because it is the statement the page exists for.
- **"Follow one question"** is one frame with a 2px ink border: the label "The aim", the line that says it cannot be done today, and four numbered beats with small pictures (blue figures for members, the record and vote icons for what they write and cast). The frame keeps the label and the beats together at every width.
- **"Beside every step"** sits on Chart Field with a 6px radius, set apart from the numbered steps, and is as tall as its words. It is the second use of the field tint after the status board, and the only one on this page.
- **Source marks** are small boxed numerals in Word Blue with a 44px target; each jumps to a numbered "Sources" list at the end of the page, where the link text names the publisher.
"What we have not solved" is a plain list of hairline rows, never a warning note.

The page ends its own words with a sign-off under "What you can do now": both co-leads and the date they agreed the text, in Jost 500 over a hairline. It is the only signed text on the site. Change the date only when both agree a new text.

### Cards / Containers
- **Rule box** (not on any page since 1 January 2027, when the audit rule came off at Eston's ask; the site says nothing about an audit): Paper ground, 2px Ink border, 6px radius, 1.25rem padding, 44rem max.
- **Warning note:** Warning Wash ground, a 1px vermilion rule on the left, 1rem by 1.1rem padding, bold Not-Yet Words opener, 38rem measure.
- **Status board:** a full-width section on Chart Field; a key that explains the four figures once (below 30rem "Key:" takes its own line, so the four states stand together), then groups, each under a 1px ink rule and a 1.5rem Jost title. Every row carries its own figure, so a row keeps its status when it is read or quoted alone, and the figures down the left edge are the count. Rows are separated by hairlines.
- **History** ("Where this comes from"): three dated entries in a row (2021, 2024, 2026), each under a 1px ink rule with the year as its title, a short Small text and one bold link; the research is a fourth entry of its own. There is no toggle. The two old PDFs are linked here and nowhere else.
- No shadows on any container (see Elevation & Depth).

### Inputs / Fields
- **Style:** Paper ground, 2px Ink border, 6px radius, 48px tall, body type; label above in Atkinson 700. The example address is Placeholder Grey.
- **Focus:** the shared 3px Word Blue outline at a 3px offset.
- **Error:** the border turns Not-Yet Words and the ground Warning Wash, with a bold message under the field, and the field is marked invalid for screen readers.
- **Messages:** the result panels and the form's own note (still loading, offline, did not load) have a 2px Ink border on Chart Field; the error panel uses the vermilion pair. Focus moves to a result panel when it appears. The form's own note stands right above the Join button, and the page scrolls just far enough to show both (22 Dec 2026). The success panel opens with a bold "You are not on the list yet."

### People
- **Co-leads:** a Vouched Blue figure at 28 by 56px, the name as a Title, a body paragraph; two-up from 40rem.
- **Advisors:** below the co-leads, under a hairline and a Title that says "Advisors". The same blue figure at 18 by 36px, the name in Body strong, one Small line in Soft Ink giving the organisation and what the person did; three-up from 56rem. A tier is shown by size, never by a different figure or colour.

### Navigation
- **Style:** a header row (52px on phones, 60px from 40rem) over a 1px Hairline that stops at the gutters: the GDI mark at 32px plus the name in Jost 600 on the left; Jost 500 nav links on the right, 44px tall, rounded 6px. The same header on every page.
- **Links:** The aim, Where it stands, Who we are, For builders, and the ink "Join" button. All five show from 58rem. Below that: The aim, For builders and Join. Below 40rem the name becomes a two-line lockup at 0.85rem ("Global Democracy" over "Initiative"), so the first phone screen says who is asking, and "For builders" becomes "Builders", which shows from 25.5rem. From 320px the header is one row: the lockup, The aim and Join. At 200% text it takes a second row (a third on a 412px phone) and nothing runs off the screen. The confirmed page has no Join button.
- **States:** hover tints a link with Chart Field and a press with Hairline; the link of the page being read is marked `aria-current="page"` and underlined at 2px.
- **Footer:** a 1px ink rule, one Small sentence in Soft Ink, the copyright line, and every link of the site (Home, The aim, The aim in full, Where it stands, Who we are, For builders, Support the work, Email us, Imprint, Privacy, GitHub), each 44px tall. "Support the work" goes to the project's Open Collective page and "Email us" to the contact address (22 Dec 2026). The same on every page.

### Links
- Word Blue, 1px underline at a 0.18em offset; hover and press thicken the underline to 2px. Footer links use Soft Ink. The link to the research in a co-lead's card is bold, because it is the way to the research from the vision page. Standalone links carry 44px targets; inline links in prose take the WCAG 2.5.8 inline exception.

### Code
(21 Dec 2026, proposed, awaiting the owner's yes.) Commands and names a reader types or copies. Set in the device's own monospace font (`ui-monospace, SFMono-Regular, SF Mono, Menlo, Consolas, Liberation Mono, DejaVu Sans Mono, monospace`); no font file is loaded. One colour, Ink; no syntax colours. A block has a Paper ground, a 1px Ink border, 6px radius, 0.8rem by 1rem padding and 0.9rem type at 1.7. Its lines never wrap: the block scrolls sideways inside its own box, and the page never does. It takes keyboard focus and has a label, so it can be scrolled without a mouse. Inline code is 0.9em on Chart Field with a 3px radius. Builder page only.

### Diagrams (builder page)
Still pictures in the page's figures and icons: they do not move. Labels are Atkinson at 14 units in drawings about 320 units wide, capped at 24 to 25rem, so 12px or more on a 320px phone. Thin 1px ink lines that run off the picture are links to members not shown. In the vouching diagram blue means what it means in the hero: the newcomer, who carries a label, and the four members who approved the newcomer. Host figures stand beside the node they run (see the Kinds of People Rule). Each diagram names system colours for forced-colours mode.

### The Vouching Figure Block (signature)
The hero: three rows of ink figures with a gap in the middle row. On load, once, the newcomer drops into the gap (0.7s), four short blue links draw from the newcomer to four people around it, and those four and the newcomer turn Vouched Blue, about 1.5s in all on an expressive ease-out. With reduced motion the end state shows at once. Caption in the Caption style: "You are verified when people already verified on Gloki confirm you are a real person: all of them while there are fewer than four, then four. The aim is four people who know you." The picture draws the aim; the caption says what is true today first. The builder page repeats the rule as a static before-and-after diagram in the same figures, and the confirmed page as a small scene: you in blue, four outlines around you.

### Story Count
One ink figure, then a hundred Counterfeit Grey copies in four rows of twenty-five: the picture draws what the sentence beside it says, one person making a hundred accounts. Change the sentence and the picture together.

### States and access
- **Pressed:** every control answers a tap at once (see Buttons, Navigation, Links; a sign-up choice goes to Hairline).
- **Forced colours** (Windows high contrast): inside every `svg` the colour names point at system colours, so ink figures take the text colour and the people hues take the highlight colour; ink buttons get an edge; a chosen sign-up choice gets a second line; the mark and the dithered pictures are turned over on a dark theme.
- **Print:** the words and the figures, without the controls; outside links print their address.
- **Motion:** the hero plays once; smooth scrolling and the spinner stop under `prefers-reduced-motion`.

## Do's and Don'ts

### Do:
- **Do** draw every person with the one pictogram symbol, and let its fill carry status: solid live, half in test, outline planned, dashed research.
- **Do** use the four `#s-…` symbols for every status figure, on every page.
- **Do** keep green (#17995f) and ochre (#b97a08) for the figures of builders and carriers, beside the words that name them.
- **Do** keep brand blue (#3b82f6) for figures, links between figures and the member's sign-up figure; use #1d4ed8 for every blue word, the focus ring and selection.
- **Do** mark what is not true yet with bold #b42318 "Not yet:" text, and keep vermilion #e0412b for graphics.
- **Do** open each section with a 2px ink rule and the fluid section padding, and each item inside it with a 1px ink rule, so the page keeps its chart-sheet rhythm.
- **Do** set headings, nav, buttons, labels and the figure caption in Jost; set every sentence in Atkinson Hyperlegible at 17px or larger, on a 38rem measure.
- **Do** keep every standalone target at 44px or more, buttons and fields at 48px, and show the 3px Word Blue focus ring on everything focusable.
- **Do** show the end state of any motion under `prefers-reduced-motion`.
- **Do** change the header, the footer and the sprite in `index.html`, then run `docs/tools/sync-shared.py`.
- **Do** mark words that are not final with the `data-placeholder` attribute, and take it off when the owner has said yes. It has no look of its own.

### Don't:
- **Don't** set text in brand blue or put white text on brand blue; that pairing is the app's exception, not the page's.
- **Don't** add a second ink band, put links or blue words on the band, or give its crowd a unit.
- **Don't** give a step of the road a board status the board does not show, or call "The aim" a status.
- **Don't** add shadows, gradients, glows, or a glowing node-network illustration; the world refuses the crypto page.
- **Don't** use cream grounds, serif display type or stock photography; the world refuses the NGO brochure.
- **Don't** add a dark theme by halves: the figures are ink on nothing.
- **Don't** give figures faces, outlines on solid fills, or a second drawing style; there is one pictogram for people.
- **Don't** fill or colour an object icon, or use one to show status; status belongs to the figures.
- **Don't** use grey figures for anything but fake accounts in a count.
- **Don't** use hairline grey as a section divider; section rules are ink.
- **Don't** thicken the warning note's vermilion side rule beyond 1px or turn it into a coloured stripe on other containers.
- **Don't** colour code or load a font for it.
- **Don't** treat the yellow `mark.todo` placeholders as part of the system; no page uses one today, and none may ship.
- **Don't** add uppercase kickers, eyebrows or letter-spaced labels above headings.
