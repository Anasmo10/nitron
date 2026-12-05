// node render_v3.js <hook N|B|C> <f0> <f1> <outdir> [--safe]  → full frames (picture + liquid glass graphics), JPEG q95
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [v, f0, f1, out] = [process.argv[2], +process.argv[3], +process.argv[4], process.argv[5]]; const safe = process.argv.includes('--safe'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => console.log('PAGE ERROR', e.message)); p.on('console', m => { if (m.type() === 'error') console.log('CONSOLE', m.text()); });
  await p.goto('file://' + path.resolve(__dirname, 'ov_v3.html')); await p.evaluate(() => window.ready()); if (safe) await p.evaluate(() => { SAFE = true; });
  for (let f = f0; f <= f1; f++) { const bg = `file:///home/user/work/ad1/base_v3/${String(f).padStart(5, '0')}.jpg`;
    const ok = await p.evaluate(u => window.setBG(u), bg); if (!ok) { console.log('NO BG', f); process.exit(1); }
    await p.evaluate(([t, v]) => window.render(t, v), [f / 30, v]);
    await p.screenshot({ path: `${out}/${String(f).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 95 }); }
  await b.close(); console.log('frames', v, f0, f1, 'done');
})();
