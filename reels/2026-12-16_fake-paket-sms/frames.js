// node frames.js <html> <outdir> <scene> <seconds> [transparent] [MIN] [CR]
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const [html, out, scene, secs, transp, MIN = '?', CR = '?'] = process.argv.slice(2);
  fs.mkdirSync(out, { recursive: true });
  const src = fs.readFileSync(html, 'utf8').replace('__MIN__', MIN).replace('__CR__', CR);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.setContent(src, { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const n = Math.round(parseFloat(secs) * 30);
  for (let i = 0; i < n; i++) {
    await p.evaluate(([s, t]) => window.render(s, t), [scene, i / 30]);
    await p.screenshot({ path: `${out}/${String(i).padStart(4, '0')}.png`, omitBackground: transp === '1' });
  }
  await b.close();
  console.log(scene, n, 'frames');
})();
