# GDI site: design review built, joined into one site, vision words in (21 Dec 2026)

Paste everything below the line into a new Claude Code session to pick up. It follows
`2026-11-27-gdi-site-shipped.md`.

---

You are continuing work on the Global Democracy Initiative site, repo
`young-world-federalists/gloki-site`. GitHub Pages publishes `main` to
https://globaldemocracyinitiative.org, so **merging is publishing**: never merge without Eston's yes
in the session.

**Nothing below is live.** It is on the branch `claude/project-thread-9m9y8h`. When this note was
written none of this work was pushed and there was no pull request: the branch's copy on GitHub
was the same as `main`, which is still the site of 1 December.

## What happened

On 21 December a panel of fourteen reviewers, one lens each (six audiences, eight crafts), read
the live site. The lead turned their reports into ten decisions. Three teams built in parallel
(home page, builders page, system), and an integration pass joined their work and put in the
vision words that Eston read and answered with "Looks good".

## What changed

**Home page**
- New order: hero, the problem story, the aim, what we're building, three ways to take part, the
  beta, the status board, who we are, a closing line with a Join button.
- The aim is a section of its own (`#aim`): one band of ink with white type and a crowd of white
  figures, then "The road from here" in four steps drawn as growing crowds. Step 1 is "In test"
  with a "We are here" tag, step 2 "Planned", steps 3 and 4 carry the label "The aim", which is
  not a status. A link under the road goes to `vision.html`.
- Hero: on desktop the headline spans both columns at up to 4.5rem. On phones the header shows the
  full name as a two-line lockup beside the mark, and the order is headline, one line of what we
  want, a small figure block beside its caption, a quiet line "In test. Not open yet.", the form.
- Words: the approved copy, section 1 in full and section 2 edits 1 to 9 and 12. Vouching now
  reads "today one verified member, the aim is four people who know you" in the hero, the card,
  the beta steps and on the builders page. Title, description and share tags are the approved ones.
- Status figures are redrawn as four shared symbols; "in test" is a vertical half. The status
  board is two balanced columns with a figure on every row. Row texts and statuses are untouched.
- History is a dated row (2021, 2024, 2026) inside "Who we are"; the toggle is gone.

**Builders page**
- Opens like a project page: a facts sheet, a contents row (a second column from 70rem), steps to
  run a node, links to the node's own documents.
- New section "Host a node" (`#host`): what hosting asks today, what a host can see, what we
  cannot say yet. The home page's third door links to it.
- A code style, diagrams that hold still, and three ways forward at the end.

**Every page**
- One header, one footer and one sprite, copied from `index.html` by
  `docs/tools/sync-shared.py`. The footer has a new link "The aim in full".
- A real `404.html`. `confirmed.html` is a welcome with next steps. The legal pages read as
  documents and are dated 21 December 2026.
- Heads: canonical addresses, share tags, a new share image, a touch icon, `favicon.ico`,
  `robots.txt`, `sitemap.xml`.
- CSS: fallback fonts sized to the web fonts, every colour a token, light only, forced colours,
  pressed states, form error states, print.
- `DESIGN.md` and `README.md` describe the site as built.

## Measured on the branch (Chromium, 21 Dec)

- Join button, bottom edge: 637px at 360 by 740 and at 360 by 640 (636px before the new words);
  707px at 1280 by 800 (679px before). Inside the first screen in all three. At 320 by 568 it is
  at 748px, below the first screen, as it was before.
- Header: one row at 320, 360 and 412 wide. At 200% text it takes two rows at 320 and 360 and
  three at 412. No sideways scroll.
- No sideways scroll on any page at 320, 360 or 1280 wide, plain, at 200% text, or with the WCAG
  text-spacing values.
- axe-core (WCAG 2.0 to 2.2 A and AA, and best practice): 0 violations on all six pages at 360 and
  1280 wide.
- The change from colour values to tokens left every page the same, pixel for pixel, at 360 and
  1280 wide.
- First-party weight on a phone, as sent: home 83 KB, builders 77 KB, the others 53 to 56 KB.
- Every internal link and anchor resolves, counting `vision.html` as present.

## What waits, and for whom

**For whoever merges**
1. `vision.html` is being built on its own branch (`team/vision` when this was written). This
   branch already links to it from the road, every footer and the sitemap, so **this branch must
   not be published without it**. After merging it: that page was written with the old header and
   has one symbol of its own (`#i-vote`). Put the symbol into the sprite in `index.html`, then run
   `python3 docs/tools/sync-shared.py`. Both branches change `style.css`; expect a small conflict.
2. Look at the merged site once more at 360 and 1280 wide, and run the link check again.

**For Eston**
3. A yes or no on what is new in `DESIGN.md`, each marked "21 Dec 2026, proposed": the ink band
   (once, home page only), the road with its "We are here" tag, the label "The aim", the code
   style on the builders page, and a third place for ochre (the host figures under "Host a node").
4. Words still marked `data-placeholder`, because the approved copy does not cover them:
   - the hero's status line: "In test. Not open yet. See where it stands";
   - the note under the road's pictures: "The pictures show the order of the steps, not real
     numbers." The copy has no such line. It was kept because the crowds could be read as counts;
   - the link "What hosting a node involves" under "Carry the network";
   - the last line of `confirmed.html`, which repeats the headline.
5. Choices made in the build that you may want to undo: step titles show their number
   ("Step 1. Real people"); the words "status board below" and "before an independent security
   audit" are links; on phones under 408px wide the header shows "The aim" and "Join" only
   ("Builders" is in the footer); `confirmed.html` has no Join button.

**For both co-leads**
6. The status board still says "Last updated: 27 November 2026" (copy edit 10). The road sends
   every reader there. Check each row and refresh the date. Nobody changed a row or the date.
7. Copy edit 11, the history note about what changed since the 2024 paper, is not applied. It
   needs both co-leads to confirm each fact.
8. The five lines listed in section 5 of the vision copy, among them the one sentence of the aim
   and the line that names a world parliament. The second co-lead had not seen the text.

## Looked wrong, not fixed

Each of these needs a decision, not a design change.

- The footer now says "No analytics or ad trackers on this site." The privacy page says Brevo
  tells us whether emails were opened and which links were clicked. Both are true, but a reader
  may not expect the second.
- The imprint says the project is "run by the Young World Federalists". The home page says two
  volunteers make the decisions.
- The home card says "A node is a small server that keeps a copy of the network". The builders
  page says a node does not keep a copy of a whole network.
- The 2026 history entry says the beta "tests vouching by people who know you", while the new
  words say that today one verified member confirms you.
- `PRODUCT.md` still describes four people vouching as the way in and a node as a copy of the
  network. It was not edited.
- The abbreviation "GDI" is used in "Who we are", the history and the footer, and is no longer
  shown in the header. No sentence introduces it.
- GitHub Pages publishes `docs/` and the `.md` files. `robots.txt` asks crawlers to stay out. The
  repo is public anyway.
- `.impeccable/design.json` and `.impeccable/surfaces/index-html.md` are from October and
  November and do not match the site now.
- The builders page and the legal pages have no dithered crowd above the footer; the home,
  confirmed and not-found pages do.
- At 320px wide the form's question wraps badly ("Pick" on one line, "any." on the next).

## Not verified

- **No real waitlist submit.** Automated browsers cannot pass Turnstile, and Brevo and Cloudflare
  were blocked in every test here. The form's markup, ids, classes and field names are unchanged
  except for one sentence of fine print, and the new `?way=` links were tested only up to ticking
  the box. Submit once on a phone after this ships, and check that the choice arrives in Brevo.
- No real phone, no Safari, no Firefox, no screen reader. Everything was measured in Chromium.
- Forced colours were checked in Chromium's emulation, not on Windows.
- The share preview (title, description, image) was not tested in WhatsApp, Signal or any
  social site. They cache old previews.
- 200% text was tested by doubling the root font size. A phone's own text-size setting may behave
  differently.
- The four outside facts on `vision.html` and their sources belong to that page's branch and were
  not checked here.
- The 27 November list is still open where it was not touched: a test of both Brevo emails in a
  real inbox, Brevo's other surfaces, and a lawyer's look at the imprint and privacy wording.

## Round two (22 Dec 2026)

Seven new reviewers walked the rebuilt site as a newcomer, a phone user, a builder, a funder, a
world federalist scholar, a sceptic and a visual designer. All seven judged it better than the old
site. Their defects were fixed on this branch, and the copy owner revised some words in answer.
The sections above describe the first round and are left as written; where they differ, this
section is the newer one (`vision.html` is on this branch, and no `data-placeholder` marks remain).

**Fixed**
- The link "status board below" under the road could not be clicked from about 1200px wide: the
  empty box of step 4's crowd lay over it. Every link on every page was then tested at 360 and
  1280 wide; none is covered.
- The dashed "research" figure broke into specks at 12 to 17px. It has a new drawing.
- The road's crowds are 5, 10, 20 and 40 figures, and the footer crowd is smaller on wide
  screens, so the page no longer climbs again after the dark band.
- The hero crowd is cut at 60% of a figure at the screen edge at every width from 1152 to 2600.
- Road titles no longer break into three lines between 896 and 1023px.
- When the mailing script has not loaded, the form's note now stands above the Join button, in
  view on a 360x640 phone. The three sign-up tiles show a box to tick.
- After the form: the panel says the visitor is not on the list until they click the link in the
  email, and what to do if no email comes.
- A Join link under the road; the vision page offered from the confirmed and not-found pages;
  "Email us" and "Support the work" in every footer; the imprint linked from "Legal home".
- Builders page: the vouching picture labels the newcomer, four repeated sentences are cut (each
  fact still stands elsewhere on the page), and each section ends with a way back to the contents
  on small screens.
- Phone home page at 360 wide: 11,849px before round two, 11,516px after, with the new words in.

**Words placed on 22 Dec, not yet approved by either co-lead**
- Under the headline: "We are volunteers. Our app is the first step."
- Link preview: "In test, not open yet: confirming each member is a real person."
- Card "One person, one vote": "Not solved yet: vouching shows a person is real, not that they
  have only one account."
- Under the status board's key: "In test means the two of us are trying it on our own node. It is
  not open yet."
- Beta step "Get vouched for": "Today one verified member vouches for you: they confirm you are a
  real person. The aim is four people who know you."
- Vision page: "There is no permanent way for people in every country to vote on them."; a
  sentence that members choose to join, so a result does not show what a whole country thinks; a
  rewritten second paragraph under "Beside other work"; a longer "One account each" that says the
  beta gives up the random choice of vouchers; "no fair way in yet" for people who know no member;
  two new unsolved items (pressure and vote buying, no outside audit); a link to the builders
  page's gaps; "Every expense paid from our Open Collective page is public."; one new sentence
  each under Join and Fund.
- One advisor's line under "Who we are" now says he initiated and coordinated GDI, which began in
  2021 as a coalition. The three advisors have not been asked to check their lines.

**Raised in round two and left for the co-leads**
- Builders page: "No personal ledger yet" may be out of date; secret ballots and encryption are
  listed as places to start although prototypes exist; the app has no run steps; the last button
  is the waitlist and not a first task.
- The home card invites people with a Raspberry Pi, while the builders page says no guide
  confirms a Pi is enough.
- The mailing and captcha scripts load on every visit to the home page. The privacy page can be
  read as if they load only for people who use the form.
- Nothing names the next milestone on the road, and only one sentence says what a gift pays for.
- On wide screens the third sign-up choice sits alone on a second row.
- The phone home page is still about 18 screens long. Folding the advisors and the history would
  save about 1,100px; they were kept open.

**Still not verified**: Safari, Firefox, a real phone, a real waitlist sign-up, the Open
Collective page's own wording, and the fallback for browsers without the CSS `mod()` function
(the hero crowd then ends at the screen edge without a planned cut).
