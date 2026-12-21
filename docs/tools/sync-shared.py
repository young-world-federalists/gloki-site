#!/usr/bin/env python3
"""Copy the parts every page shares from index.html to the other pages.

The site has no build step, so the SVG sprite, the header and the footer are written out in every
page. index.html holds the master copy. After changing any of the three there, run from the repo root:

    python3 docs/tools/sync-shared.py

What changes on the way:
- in-page links (#aim, #works, #who, #join) become ./#aim and so on, and the footer starts with Home;
- aria-current="page" moves from the brand link to the link of the page being written;
- 404.html gets root-absolute addresses, because GitHub Pages serves it at any depth;
- confirmed.html has no Join button: its reader has just joined.

A page that is not there is skipped. Nothing else in a page is touched. If a page uses a symbol that
only its own old sprite had, the script stops and names it: add that symbol to index.html first.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAGES = {
    "build.html": {},
    "vision.html": {},
    "privacy.html": {},
    "imprint.html": {},
    "confirmed.html": {"join": False},
    "404.html": {"root": True},
}
NOTE = "  <!-- The sprite, the header and the footer are copied from index.html by docs/tools/sync-shared.py. Change them there. -->\n"
SPRITE = re.compile(r'  <svg width="0" height="0" style="position:absolute".*?</svg>\n', re.S)
HEADER = re.compile(r'  <header class="wrap top">.*?</header>\n', re.S)
FOOTER = re.compile(r'  <footer class="foot">.*?</footer>\n', re.S)


def one(pattern, text, what):
    found = pattern.findall(text)
    if len(found) != 1:
        sys.exit(f"index.html: expected one {what}, found {len(found)}")
    return found[0]


def adapt(block, name, opts):
    block = block.replace(' aria-current="page"', "")
    block = block.replace('href="#', 'href="./#')
    block = block.replace('<span class="foot-links">', '<span class="foot-links"><a href="./">Home</a> ')
    if opts.get("join") is False:
        block = re.sub(r'\n[^\n]*class="nav--join"[^\n]*', "", block)
    block = re.sub(r'(<a\b[^>]*href="%s")' % re.escape(name), r'\1 aria-current="page"', block)
    if opts.get("root"):
        block = block.replace('href="./#', 'href="/#').replace('href="./"', 'href="/"')
        block = re.sub(r'(href|src)="(?!https?:|mailto:|/|#)', r'\1="/', block)
    return block


def main():
    index = (ROOT / "index.html").read_text(encoding="utf-8")
    sprite = one(SPRITE, index, "sprite")
    header = one(HEADER, index, "header")
    footer = one(FOOTER, index, "footer")
    for name, opts in PAGES.items():
        path = ROOT / name
        if not path.exists():
            print(f"{name}: not there, skipped")
            continue
        page = path.read_text(encoding="utf-8")
        before = page
        page = page.replace(NOTE, "")
        if SPRITE.search(page):
            page = SPRITE.sub(lambda m: NOTE + sprite, page, count=1)
        else:
            page = re.sub(r"(<body[^>]*>\n)", lambda m: m.group(1) + NOTE + sprite + "\n", page, count=1)
        for pattern, block, what in ((HEADER, header, "header"), (FOOTER, footer, "footer")):
            if len(pattern.findall(page)) != 1:
                sys.exit(f"{name}: expected one {what}")
            page = pattern.sub(lambda m: adapt(block, name, opts), page, count=1)
        # A page may not point at a symbol that only its old sprite had: add the symbol to index.html first.
        ids = set(re.findall(r'\bid="([^"]+)"', page))
        lost = sorted({ref for ref in re.findall(r'href="#([^"]+)"', page) if ref not in ids})
        if lost:
            sys.exit(f"{name}: not written. These are used but not defined after the copy: {', '.join(lost)}. "
                     "Put the missing symbols in index.html's sprite, then run again.")
        if page != before:
            path.write_text(page, encoding="utf-8")
        print(f"{name}: {'updated' if page != before else 'already in step'}")


if __name__ == "__main__":
    main()
