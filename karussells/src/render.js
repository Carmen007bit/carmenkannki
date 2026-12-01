// Karussell-Renderer „Die blonde Linie“ – carmenkannki
// Nutzung: node src/render.js <spec.json> <ausgabeordner>
// Baut alle Folien nebeneinander auf einer Leinwand (damit die blonde Linie
// durchgehend ist) und schneidet sie als PNG 1080 × 1350 aus.
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const W = 1080, H = 1350;
const BASE = {
  aubergine: '#1B0F1F', flaeche: '#2E1A35', pink: '#FF6B8B',
  blond: '#F6D98A', creme: '#FBF3EA', flieder: '#CDBBD2', linie: '#F6D98A', trenn: '#4a3352',
};
// Umgekehrte Variante (Ohne Filter / Klartext): Korallpink als Fläche, Aubergine als Schrift
const INVERS = {
  aubergine: '#FF6B8B', flaeche: 'rgba(27,15,31,.10)', pink: '#FBF3EA',
  blond: '#1B0F1F', creme: '#1B0F1F', flieder: '#4a1f2e', linie: '#1B0F1F', trenn: 'rgba(27,15,31,.18)',
};
let C = BASE;

// ---------- Mini-Carmen (Strichfigur, Creme, Haare blond) ----------
function miniCarmen(pose, x, y, s = 1) {
  const st = `stroke="${C.creme}" stroke-width="${5 / s}" fill="none" stroke-linecap="round" stroke-linejoin="round"`;
  const hair = `stroke="${C.blond}" stroke-width="${6 / s}" fill="none" stroke-linecap="round"`;
  const head = `<circle cx="0" cy="0" r="34" ${st}/>`;
  const hairP = `<path d="M-36 4 C-44 -40 -6 -52 18 -40 C40 -30 44 -6 36 10 M-36 4 C-40 40 -30 70 -22 82 M36 10 C42 40 36 64 30 76" ${hair}/>`;
  const body = `<path d="M0 34 L0 150 M0 150 L-30 230 M0 150 L30 230" ${st}/>`;
  let arms = '', extra = '', face = '';
  switch (pose) {
    case 'lupe':
      arms = `<path d="M0 70 L-48 120 M0 70 L54 40" ${st}/>`;
      extra = `<circle cx="80" cy="18" r="26" stroke="${C.pink}" stroke-width="${6 / s}" fill="none"/><path d="M62 38 L52 50" ${st}/>`;
      face = `<path d="M-12 -4 L-12 2 M12 -4 L12 2 M-8 16 Q0 20 8 16" ${st}/>`;
      break;
    case 'haende-ueber-kopf':
      arms = `<path d="M0 70 L-46 20 L-18 -46 M0 70 L46 20 L18 -46" ${st}/>`;
      face = `<path d="M-14 -6 L-8 0 M-14 0 L-8 -6 M8 -6 L14 0 M8 0 L14 -6 M-8 18 Q0 12 8 18" ${st}/>`;
      break;
    case 'zeigt':
      arms = `<path d="M0 70 L-40 120 M0 70 L70 40 L92 36" ${st}/>`;
      face = `<path d="M-12 -4 L-12 2 M12 -4 L12 2 M-8 14 Q0 20 8 14" ${st}/>`;
      break;
    case 'daumen-hoch':
      arms = `<path d="M0 70 L-40 120 M0 70 L46 60 L46 26 M40 36 L52 30" ${st}/>`;
      face = `<path d="M-14 -2 Q-10 -8 -6 -2 M6 -2 Q10 -8 14 -2 M-10 14 Q0 24 10 14" ${st}/>`;
      break;
    case 'denkt':
    default:
      arms = `<path d="M0 70 L-40 120 M0 70 L34 100 L18 30" ${st}/>`;
      face = `<path d="M-12 -4 L-12 2 M12 -4 L12 2 M-6 16 L8 16" ${st}/>`;
      extra = `<text x="56" y="-36" font-family="Fraunces" font-style="italic" font-size="46" fill="${C.pink}">?</text>`;
  }
  return `<g transform="translate(${x} ${y}) scale(${s})">${hairP}${head}${face}${body}${arms}${extra}</g>`;
}

// ---------- Folien-Bausteine ----------
const esc = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
// *Wort* -> kursiv Korallpink
const md = (t) => esc(t).replace(/\*(.+?)\*/g, '<em>$1</em>').replace(/\n/g, '<br>');

function slideHTML(sl, i, n, spec) {
  const counter = n > 1 ? `<div class="counter">${i + 1}/${n}</div>` : '';
  const label = `<div class="label">${esc(sl.label || spec.serie)}</div>`;
  const handle = `<div class="handle">@carmenkannki</div>`;
  let inner = '';
  switch (sl.type) {
    case 'titel':
      inner = `
        <div class="titel-claim">${md(sl.claim)}</div>
        <div class="titel-sub">${md(sl.sub)}</div>
        <div class="wischen">Weiter wischen</div>`;
      break;
    case 'text':
      inner = `
        ${sl.kicker ? `<div class="kicker">${esc(sl.kicker)}</div>` : ''}
        <div class="h">${md(sl.h)}</div>
        <div class="body">${(sl.body || []).map((p) => `<p>${md(p)}</p>`).join('')}</div>`;
      break;
    case 'vorher-nachher':
      inner = `
        ${sl.kicker ? `<div class="kicker">${esc(sl.kicker)}</div>` : ''}
        <div class="h">${md(sl.h)}</div>
        <div class="vn">
          <div class="box vorher"><div class="boxlabel">Vorher</div><div class="mono">${md(sl.vorher)}</div></div>
          <div class="box nachher"><div class="boxlabel">Nachher</div><div class="mono">${md(sl.nachher)}</div></div>
        </div>
        <div class="ergebnis">${md(sl.ergebnis)}</div>`;
      break;
    case 'screenshot':
      inner = `
        ${sl.kicker ? `<div class="kicker">${esc(sl.kicker)}</div>` : ''}
        <div class="h">${md(sl.h)}</div>
        <div class="platzhalter">${esc(sl.platzhalter)}</div>
        <div class="body"><p>${md(sl.text)}</p></div>`;
      break;
    case 'spickzettel':
      inner = `
        <div class="kicker">Spickzettel · speichern</div>
        <div class="h">${md(sl.h)}</div>
        ${sl.skala ? `<div class="skala"><span>Hype</span><div class="bar"><div class="zeiger" style="left:${sl.skala}%"></div></div><span>Horror</span></div>` : ''}
        <div class="spalten">${sl.spalten.map((s) => `
          <div class="spalte"><div class="sh">${esc(s.titel)}</div><ul>${s.punkte.map((p) => `<li>${md(p)}</li>`).join('')}</ul></div>`).join('')}
        </div>
        ${sl.fuss ? `<div class="fuss">${md(sl.fuss)}</div>` : ''}`;
      break;
    case 'countdown':
      inner = `
        <div class="cd-zahl">${esc(sl.zahl)}</div>
        <div class="cd-unter">${esc(sl.unter || 'Tage bis Heiligabend')}</div>
        <div class="h cd-h">${md(sl.h)}</div>
        <div class="box nachher cd-box"><div class="boxlabel">Prompt zum Abtippen</div><div class="mono">${md(sl.prompt)}</div></div>
        <div class="fuss">${md(sl.fuss || 'Speicher dir das für später.')}</div>`;
      break;
    case 'abschluss':
      inner = `
        <div class="h gross">${md(sl.h)}</div>
        ${sl.cta ? `<div class="cta">${md(sl.cta)}</div>` : ''}`;
      inner += `</div><div class="ergebnis-ende">${md(sl.ergebnis)}`;
      break;
  }
  if (sl.bild) {
    const b64 = fs.readFileSync(path.join(__dirname, '..', sl.bild)).toString('base64');
    return `<section class="slide ${sl.type}" style="left:${i * W}px">${label}${counter}<div class="inhalt">${inner}</div><img class="comic" src="data:image/png;base64,${b64}" style="width:${sl.bildBreite || 430}px">${handle}</section>`;
  }
  const fig = sl.pose ? `<svg class="fig" viewBox="-120 -80 240 330" width="${sl.figSize || 240}">${miniCarmen(sl.pose, 0, 0)}</svg>` : '';
  return `<section class="slide ${sl.type}" style="left:${i * W}px">${label}${counter}<div class="inhalt">${inner}</div>${fig}${handle}</section>`;
}

// Blonde Linie: ein Pfad über alle Folien. Pro Folie Höhe am linken/rechten Rand.
function linePath(spec, n) {
  const ys = spec.linie || Array.from({ length: n + 1 }, (_, k) => (k % 2 ? 1215 : 1245));
  let d = `M ${spec.linienStart?.x ?? 96} ${spec.linienStart?.y ?? ys[0]}`;
  if (spec.linienStart) d += ` C ${spec.linienStart.x + 300} ${spec.linienStart.y}, ${W - 300} ${ys[1]}, ${W} ${ys[1]}`;
  for (let k = spec.linienStart ? 1 : 0; k < n; k++) {
    const x0 = k * W, y0 = ys[k], y1 = ys[k + 1];
    if (k === n - 1 && spec.linienEnde) {
      const e = spec.linienEnde; // endet als Unterstrich unter dem Ergebnis
      d += ` C ${x0 + e.x1 * 0.5} ${y0}, ${x0 + e.x1 * 0.5} ${e.y}, ${x0 + e.x1} ${e.y} L ${x0 + e.x2} ${e.y}`;
    } else {
      d += ` C ${x0 + 360} ${y0}, ${x0 + W - 360} ${y1}, ${x0 + W} ${y1}`;
    }
  }
  return `<svg class="linie" width="${W * n}" height="${H}" viewBox="0 0 ${W * n} ${H}"><path d="${d}" stroke="${C.linie}" stroke-width="5" fill="none" stroke-linecap="round"/></svg>`;
}

function pageHTML(spec) {
  const n = spec.folien.length;
  return `<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,600;1,9..144,600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{background:${C.aubergine};width:${W * n}px;height:${H}px;position:relative;overflow:hidden;font-family:Inter,sans-serif;color:${C.creme}}
.slide{position:absolute;top:0;width:${W}px;height:${H}px;padding:96px 96px 0;background:${C.aubergine}}
.slide:nth-child(even){background:${C.aubergine}}
.label{font-size:22px;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:${C.blond}}
.counter{position:absolute;top:96px;right:96px;font-size:22px;color:${C.flieder};letter-spacing:.08em}
.handle{position:absolute;left:96px;bottom:64px;font-size:24px;color:${C.flieder}}
.inhalt{margin-top:64px;max-width:888px;position:relative;z-index:2}
em{font-style:italic;color:${C.pink}}
.titel-claim{font-family:Fraunces,serif;font-weight:600;font-size:88px;line-height:1.06;letter-spacing:-.01em;margin-top:120px}
.titel-claim em{font-family:Fraunces,serif}
.titel-sub{font-size:38px;line-height:1.35;margin-top:44px;color:${C.creme};max-width:640px}
.wischen{position:absolute;top:900px;left:0;font-size:22px;color:${C.blond};letter-spacing:.1em}
.kicker{font-size:24px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:${C.pink};margin-bottom:28px}
.h{font-family:Fraunces,serif;font-weight:600;font-size:72px;line-height:1.08;margin-bottom:40px}
.h.gross{font-size:84px;margin-top:80px}
.body p{font-size:38px;line-height:1.42;margin-bottom:28px;max-width:820px}
.body p em{font-style:normal;font-weight:600}
.vn{display:flex;flex-direction:column;gap:24px}
.box{border-radius:20px;padding:28px 32px;background:${C.flaeche}}
.box.nachher{outline:4px solid ${C.pink}}
.boxlabel{font-size:20px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:${C.flieder};margin-bottom:12px}
.mono{font-size:32px;line-height:1.4}
.mono em{font-style:normal;color:${C.pink};font-weight:600}
.ergebnis{font-size:36px;line-height:1.4;margin-top:36px;font-weight:600}
.platzhalter{border:4px dashed ${C.pink};border-radius:20px;height:520px;display:flex;align-items:center;justify-content:center;text-align:center;padding:40px;font-size:30px;color:${C.pink};margin-bottom:36px;background:${C.flaeche}}
.spalten{display:flex;gap:32px}
.spalte{flex:1;background:${C.flaeche};border-radius:20px;padding:30px}
.sh{font-family:Fraunces,serif;font-style:italic;font-size:40px;color:${C.blond};margin-bottom:16px}
.spalte ul{list-style:none}
.spalte li{font-size:29px;line-height:1.35;padding:10px 0;border-bottom:1px solid ${C.trenn}}
.spalte li:last-child{border-bottom:0}
.fuss{font-size:28px;color:${C.flieder};margin-top:28px;line-height:1.4}
.skala{display:flex;align-items:center;gap:20px;font-size:24px;letter-spacing:.12em;text-transform:uppercase;color:${C.flieder};margin:-8px 0 36px}
.bar{flex:1;height:6px;background:${C.flaeche};position:relative;border-radius:3px}
.zeiger{position:absolute;top:-18px;width:6px;height:42px;background:${C.blond};border-radius:3px}
.ergebnis-ende{position:absolute;bottom:222px;left:96px;font-family:Fraunces,serif;font-weight:600;font-size:46px;line-height:1.2;max-width:640px;z-index:2}
.cta{margin-top:56px;font-size:36px;line-height:1.4;background:${C.flaeche};border-radius:20px;padding:32px 36px;max-width:820px}
.cta em{font-style:normal;font-weight:700;color:${C.pink};letter-spacing:.06em}
.fig{position:absolute;right:80px;bottom:150px;z-index:1}
.comic{position:absolute;right:30px;bottom:0;z-index:4}
.cd-zahl{font-family:Fraunces,serif;font-weight:600;font-style:italic;font-size:200px;line-height:1;color:${C.pink};margin-top:10px}
.cd-unter{font-size:26px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:${C.blond};margin:8px 0 40px}
.cd-h{font-size:58px}
.cd-box{margin-top:8px}
.cd-box .mono{font-size:34px}
.titel .fig{right:70px;bottom:300px}
.linie{position:absolute;left:0;top:0;z-index:3;pointer-events:none}
</style></head><body>
${spec.folien.map((sl, i) => slideHTML(sl, i, n, spec)).join('\n')}
${linePath(spec, n)}
</body></html>`;
}

(async () => {
  const [specFile, outDir] = process.argv.slice(2);
  const spec = JSON.parse(fs.readFileSync(specFile, 'utf8'));
  if (spec.invers) C = INVERS;
  fs.mkdirSync(outDir, { recursive: true });
  const html = pageHTML(spec);
  fs.writeFileSync(path.join(outDir, 'vorschau.html'), html);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: W * spec.folien.length, height: H }, deviceScaleFactor: 1 });
  await page.setContent(html, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  for (let i = 0; i < spec.folien.length; i++) {
    // JPEG, weil TikTok-Fotobeiträge kein PNG annehmen
    const f = path.join(outDir, `${String(i + 1).padStart(2, '0')}.jpg`);
    await page.screenshot({ path: f, type: 'jpeg', quality: 92, clip: { x: i * W, y: 0, width: W, height: H } });
  }
  await browser.close();
  console.log(`${spec.folien.length} Folien -> ${outDir}`);
})();
