# globaldemocracyinitiative.org

The Global Democracy Initiative's site, built around Gloki, the foundation it is building. Static
HTML, one CSS file, self-hosted fonts, no framework and no build step. The design is "One figure,
one person", an Isotype world (`DESIGN.md`). The only third-party requests are the waitlist
form's: Brevo's form script and Cloudflare Turnstile, on the home page only. Deploys from `main`
with GitHub Pages. The Global Democracy Initiative is a project of Young World Federalists, Inc.,
which publishes the site.

## Pages

| File | What it is |
|---|---|
| `index.html` | The home page: the hero with the door to the app and the waitlist form (`#join`), the problem story, the aim (`#aim`: one ink band, then the road in four steps), what we're building, three ways to take part, "Use it today" (`#beta`; the id stays, other pages and emails link to it), the status board (`#works`, with the audit rule `#audit-rule`), who we are (`#who`, advisors, history `#history`), a closing line. |
| `vision.html` | The aim in full, and what is not solved. Linked from the road, the footer and the sitemap. |
| `build.html` | For builders: run a node, how the node works, known gaps, where to help, the vouching rule, planned protections, hosting a node (`#host`), other tools (`#who-counts`), the research. |
| `confirmed.html` | Where Brevo sends people after they click the confirm link (`/confirmed`). Not indexed. |
| `404.html` | Served by GitHub Pages for any address that does not exist, at any depth, so every address in it starts at the root (`/`). Not indexed. |
| `imprint.html`, `privacy.html` | The legal pages. |

Phone first (360px), under 200 KB a page with images. First-party weight on a phone, as sent
(gzip), measured 21 Dec 2026: home 83 KB, builders 77 KB, the other pages 53 to 56 KB.

## Files

- `style.css`: the one stylesheet. Every colour is a custom property in `:root`. Light only
  (`color-scheme: only light`); forced colours (Windows high contrast) and print are handled at the
  end of the file.
- **The sprite, the header and the footer are the same on every page.** `index.html` holds the
  master copy. After changing one of them there, run `python3 docs/tools/sync-shared.py`: it writes
  them into the other pages, turns in-page links into `./#...`, gives `404.html` root-absolute
  addresses and marks the page being read with `aria-current`. It stops if a page would lose a
  symbol it uses.
- Words that are not final carry the attribute `data-placeholder` (it has no look). Take it off
  when the owner has said yes. No page has one today.
- `assets/`: the GDI mark, route B (`gdi-mark.svg`, `gdi-icon-32.svg`, favicon `gdi-icon-16.svg`;
  see `docs/brand/2026-10-26/`), `favicon.ico` at the root, `apple-touch-icon.png`, the share image
  `og-image.png` (`docs/brand/2026-12-21-share/`), the two dithered pictures
  (`docs/brand/2026-11-26-dither/make.py`), the fonts (Jost and Atkinson Hyperlegible, both OFL;
  licences beside them), the 2021 concept and 2024 white paper in `assets/papers/`.
  `gloki-icon.png` is unused by the pages but kept because emails may link to it.
- `robots.txt`, `sitemap.xml`: the sitemap lists the home page, `vision.html`, `build.html` and the
  two legal pages. `robots.txt` keeps crawlers out of `docs/`, `.impeccable/` and the `.md` files,
  which GitHub Pages publishes with everything else.
- `DESIGN.md`: the design system, as built. `PRODUCT.md`: the product facts the page is written
  from (Impeccable `init`; parts of it are older than the page, see "Still open").
- `docs/positioning-gdi.md`: the locked naming (Gloki = the foundation) and the first status-board
  basis (§5). That table is from October 2026 and older than the board on the page: where they differ,
  the board is newer. Don't upgrade a status row without Ouri's sign-off.
- `docs/handoffs/`: one note per piece of work, newest last. Start with the newest.
- `.impeccable/`: the direction contract for the home page and a generated copy of the design
  tokens, from October and November 2026. Neither was updated in the December review.

## The door to the app

Since 25 Dec 2026 the home page says Gloki is open in an early version and links to
`https://app.globaldemocracyinitiative.org/` in two places: the door in the hero and "Use it today".
**To close the door**, delete everything from `DOOR:START` to `DOOR:END` in `index.html`; the page
closes up by itself. If the app itself is closed, also change the words that say it is open: the
three descriptions in the head, the hero's status line, step 2 of the road, "Use it today" (and its
link), the note under the board's key, the rows "Communities" and "Issues and votes", the 2026 history entry, and
"What happens next" in `confirmed.html`. In `vision.html`: the line above the four pictures
("Gloki today has early versions of these steps"), step 2 of the road, "Who is left out" and "Join"
under "What you can do now". In `build.html`: the row "Try it" in the facts at the top.

The sentences about vouching (all verified people while there are fewer than four, then four) follow
the app's contract `GlokiVerification.sol`. If that rule changes, change them in `index.html`,
`confirmed.html` and `build.html`.

## Waitlist

The form in `#join` posts to Brevo (the GDI account, list "GDI waitlist", attribute `INTEREST`),
with double opt-in, Cloudflare Turnstile (widget "GDI waitlist form" in the YWF Cloudflare
account) and Brevo's `main.js` showing the messages on the page. Keep the field names (`EMAIL`,
`INTEREST[]`), the three `INTEREST` values, the sitekey and the `sib-`/`entry__` classes: Brevo's
script depends on them. The choice shown as "Carry the network" submits the value "Contribute a
node". It is separate from the YWF newsletter on purpose.

A link can tick a choice: `./?way=build#join`, `./?way=node#join` and `./?way=member#join` (the
builders page uses the first two). The page's own scripts hold a press of Join while Brevo's script
is missing or has failed (after 10 seconds it counts as failed), and when Turnstile has reported an
error or its script did not load. They say so on the page, and move focus to the result. They do not
notice a Turnstile check that hangs or has not given a token yet, and once Brevo's script has loaded
they do not hold a press because the browser is offline. With JavaScript off the form posts by itself,
and only a line above the button, with the email address, tells the visitor.

## Live setup

- The site is live at globaldemocracyinitiative.org: GitHub Pages A/AAAA records on the apex and a
  `www` CNAME to `young-world-federalists.github.io`, all **DNS only** (grey cloud), HTTPS
  enforced. Keep the `CNAME` file: without it the site falls off the domain. Merging to `main`
  publishes straight away.
- Cloudflare Email Routing forwards `hello@globaldemocracyinitiative.org`, the address the pages
  and the waitlist emails give.

## Still open

The full list, with who each item waits for, is in
`docs/handoffs/2026-12-21-gdi-design-review.md`. In short:

- `vision.html` carries both co-leads' signatures of 22 Dec 2026. Its facts about the app were corrected on
  25 Dec 2026 on Eston's word; Ouri is told afterwards.
- The owner's yes on four new things in `DESIGN.md`: the ink band, the "The aim" label, the code
  style, and a third place for ochre.
- 25 Dec 2026: "Communities" and "Issues and votes" are In test since this day, on Eston's word; Ouri is
  told afterwards. Moving any other row waits for Ouri. The history note about the 2024 paper waits for both co-leads
  too.
- A real waitlist submit on the live page after this ships (Turnstile blocks automated tests), and
  a look at both Brevo emails in a real inbox.
- Have someone check the imprint and privacy wording; it was drafted from the YWF bylaws and the
  2026 UNFCCC submission, not by a lawyer.

## Local preview

    python3 -m http.server 8787

then open http://127.0.0.1:8787/.
