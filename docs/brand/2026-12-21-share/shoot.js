// Render og.svg to og-raw.png, the touch icon and favicon sizes from the mark masters, and check.png.
// Run: node shoot.js   (Playwright with Chromium; no server needed)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const HERE = __dirname, ASSETS = path.resolve(HERE, '../../../assets');
(async () => {
  const b = await chromium.launch();
  let p = await b.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 1 });
  await p.goto('file://' + HERE + '/og.svg');
  await p.screenshot({ path: HERE + '/og-raw.png' });
  await p.close();
  // Icons. The touch icon is the 32px master on white with a margin; the .ico sizes are the 16px master.
  const m32 = fs.readFileSync(ASSETS + '/gdi-icon-32.svg', 'utf8'), m16 = fs.readFileSync(ASSETS + '/gdi-icon-16.svg', 'utf8');
  for (const [name, size, svg, pad, bg] of [['touch-raw', 180, m32, 20, '#fff'], ['ico-32', 32, m16, 1, 'transparent'], ['ico-16', 16, m16, 0, 'transparent']]) {
    p = await b.newPage({ viewport: { width: size, height: size }, deviceScaleFactor: 1 });
    await p.setContent(`<style>*{margin:0}html,body{background:${bg}}svg{display:block;width:${size - 2 * pad}px;height:${size - 2 * pad}px;margin:${pad}px}</style>${svg}`);
    await p.screenshot({ path: `${HERE}/${name}.png`, omitBackground: bg === 'transparent' });
    await p.close();
  }
  // The check sheet: the wide card, the centre square, and the square as small as a chat preview shows it.
  const png = fs.existsSync(ASSETS + '/og-image.png') && process.argv[2] === 'final' ? ASSETS + '/og-image.png' : HERE + '/og-raw.png';
  const data = 'data:image/png;base64,' + fs.readFileSync(png).toString('base64');
  p = await b.newPage({ viewport: { width: 1400, height: 760 }, deviceScaleFactor: 1 });
  await p.setContent(`<style>body{margin:0;padding:30px;background:#e6ded3;display:flex;gap:30px;align-items:flex-start;font:14px sans-serif}
    .sq{width:630px;height:630px;background:url(${data}) center/auto 100% no-repeat}.s{width:120px;height:120px;background:url(${data}) center/auto 100% no-repeat}
    .w{width:540px}.c{width:270px}</style>
    <div><img class="w" src="${data}"><p>wide, at 540px</p><img class="c" src="${data}"><p>wide, at 270px (a chat card)</p></div>
    <div><div class="sq"></div><p>centre square, 630px</p></div><div><div class="s"></div><p>square at 120px</p></div>`);
  await p.screenshot({ path: HERE + '/check.png' });
  await b.close();
})();
