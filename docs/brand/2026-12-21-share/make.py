"""Share image and touch icons for the GDI site (21 Dec 2026).

The share image is 1200x630 and is built so a centre-square crop (which small link previews use) still holds
the whole message: a full-width crowd with the newcomer in the middle, the headline and the name, all centred.
The crop edges fall in the gaps between figures. It carries no caption, so it states no rule as a fact.

Steps (from this folder; needs fonttools, brotli, uharfbuzz and pillow in Python, and Playwright in Node):
    python3 make.py            writes og.svg from HEADLINE below
    node shoot.js              renders og-raw.png, the icons, and check.png (wide, square, square at 120px)
    python3 make.py --shrink   cuts og-raw.png to a small palette and writes ../../../assets/og-image.png,
                               apple-touch-icon.png and ../../../favicon.ico
If the home page's h1 changes, change HEADLINE and run the three steps again. Look at check.png before shipping.
"""
import io, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
HEADLINE = ['There will be no', 'global democracy', 'without technology.']   # the home page h1, 21 Dec 2026
NAME = 'Global Democracy Initiative'
INK, BLUE, PAPER = '#111418', '#3b82f6', '#ffffff'
W, H = 1200, 630
PERSON = ('<circle cx="10" cy="5.2" r="4.6"/>'
          '<path d="M4.6 11.2H15.4Q17.4 11.2 17.6 13.4L18.6 25H15.8L15 17V39.2H10.9V27.5H9.1V39.2H5V17L4.2 25H1.4L2.4 13.4Q2.6 11.2 4.6 11.2Z"/>')

def f(v): return ('%.2f' % v).rstrip('0').rstrip('.')

_fonts = {}
def _font(name):
    from fontTools.ttLib import TTFont
    import uharfbuzz as hb
    if name not in _fonts:
        tt = TTFont(os.path.join(SITE, 'assets', 'fonts', name + '.woff2')); tt.flavor = None
        buf = io.BytesIO(); tt.save(buf); data = buf.getvalue()
        face = hb.Face(hb.Blob(data))
        _fonts[name] = (TTFont(io.BytesIO(data)), hb.Font(face), face.upem)
    return _fonts[name]

def text_path(text, name, size, x=0, y=0, tracking=0.0):
    """Outline text at baseline (x, y), kerned by HarfBuzz. Returns (path data, advance)."""
    import uharfbuzz as hb
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    tt, font, upem = _font(name)
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(font, buf, {'kern': True, 'liga': True})
    gs = tt.getGlyphSet(); order = tt.getGlyphOrder(); s = size / upem; pen_x = 0; ds = []
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        sp = SVGPathPen(gs, ntos=lambda v: ('%.2f' % v).rstrip('0').rstrip('.'))
        gs[order[info.codepoint]].draw(TransformPen(sp, (s, 0, 0, -s, x + (pen_x + pos.x_offset) * s, y - pos.y_offset * s)))
        ds.append(sp.getCommands()); pen_x += pos.x_advance + tracking * upem
    return ' '.join(d for d in ds if d), (pen_x - tracking * upem) * s

def centred(text, name, size, y, tracking=0.0, fill=INK):
    _, w = text_path(text, name, size, 0, 0, tracking)
    d, _ = text_path(text, name, size, (W - w) / 2, y, tracking)
    return f'<path fill="{fill}" d="{d}"/>', w

def og():
    parts = [f'<rect width="{W}" height="{H}" fill="{PAPER}"/>']
    # The crowd: three rows on the hero's grid (24 unit pitch, 56 unit row step), 27 across, newcomer in the middle.
    # Scale 1.75 gives a 42px pitch, so the square crop (285 to 915) cuts through a gap, not through a person.
    s, cols, top = 1.75, 13, 44
    pitch, step = 24 * s, 56 * s
    cx = W / 2
    def px(col): return cx + col * pitch - 10 * s          # left edge of the figure in column col (0 = centre)
    def py(row): return top + row * step
    vouchers = {(-1, 0), (1, 0), (-1, 2), (1, 2)}
    g = []
    for (c, r) in sorted(vouchers):                          # the four new links, as in the hero
        x1 = cx + c * 6.7 * s; y1 = py(1) + (4.4 * s if r == 0 else 35.6 * s)
        x2 = cx + c * (pitch - 5.9 * s); y2 = py(r) + (33.8 * s if r == 0 else 6.2 * s)
        g.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{BLUE}" stroke-width="{f(2 * s)}" stroke-linecap="round"/>')
    for r in range(3):
        for c in range(-cols, cols + 1):
            col = BLUE if (c, r) in vouchers or (c, r) == (0, 1) else INK
            g.append(f'<g fill="{col}" transform="translate({f(px(c))} {f(py(r))}) scale({s})">{PERSON}</g>')
    parts.append(''.join(g))
    crowd_bottom = py(2) + 40 * s
    # Headline, centred, inside the middle 630px.
    size, lead = 62, 68
    y = crowd_bottom + 40 + size * 0.7
    widest = 0
    for ln in HEADLINE:
        p, w = centred(ln, 'Jost-600', size, y, -0.012); parts.append(p); widest = max(widest, w); y += lead
    assert widest <= 630 - 2 * 28, f'headline is {widest:.0f}px wide; it must stay inside the centre square'
    # Mark and name, centred under the headline.
    mark = open(os.path.join(SITE, 'assets', 'gdi-mark.svg')).read()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', mark).group(1).split()]
    body = re.sub(r'<title>.*?</title>', '', re.sub(r'^.*?<svg[^>]*>|</svg>\s*$', '', mark, flags=re.S)).strip()
    mh = 30; ms = mh / vb[3]; mw = vb[2] * ms; nsize = 24
    _, nw = text_path(NAME, 'Jost-600', nsize)
    x0 = (W - (mw + 12 + nw)) / 2; base = y - lead + 52
    parts.append(f'<g transform="translate({f(x0)} {f(base - mh + 6)}) scale({ms:.5f}) translate({f(-vb[0])} {f(-vb[1])})">{body}</g>')
    d, _ = text_path(NAME, 'Jost-600', nsize, x0 + mw + 12, base)
    parts.append(f'<path fill="{INK}" d="{d}"/>')
    assert base + 8 <= H - 24, f'the name ends at {base + 8:.0f}; too close to the bottom edge'
    title = ' '.join(HEADLINE)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">\n  <title>{title}</title>\n  '
            + '\n  '.join(parts) + '\n</svg>\n')

def shrink():
    from PIL import Image
    raw = Image.open(os.path.join(HERE, 'og-raw.png')).convert('RGB')
    assert raw.size == (W, H)
    small = raw.quantize(colors=32, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    out = os.path.join(SITE, 'assets', 'og-image.png'); small.save(out, optimize=True)
    print('og-image.png', os.path.getsize(out), 'bytes')
    touch = Image.open(os.path.join(HERE, 'touch-raw.png')).convert('RGB').quantize(colors=32, dither=Image.Dither.NONE)
    out = os.path.join(SITE, 'assets', 'apple-touch-icon.png'); touch.save(out, optimize=True)
    print('apple-touch-icon.png', os.path.getsize(out), 'bytes')
    i32 = Image.open(os.path.join(HERE, 'ico-32.png')).convert('RGBA'); i16 = Image.open(os.path.join(HERE, 'ico-16.png')).convert('RGBA')
    out = os.path.join(SITE, 'favicon.ico'); i32.save(out, format='ICO', sizes=[(16, 16), (32, 32)], append_images=[i16])
    print('favicon.ico', os.path.getsize(out), 'bytes')

if __name__ == '__main__':
    if '--shrink' in sys.argv: shrink()
    else:
        open(os.path.join(HERE, 'og.svg'), 'w').write(og()); print('og.svg written')
