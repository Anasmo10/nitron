// node render_ov.js <variant A|B|C> <first frame> <last frame> <out dir>   → transparent PNG per frame (30 fps)
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [v, f0, f1, out] = [process.argv[2], +process.argv[3], +process.argv[4], process.argv[5]]; fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  p.on('pageerror', e => console.log('PAGE ERROR', e.message));
  await p.goto('file://' + path.resolve(__dirname, 'ov_nat.html')); await p.evaluate(() => window.ready());
  for (let f = f0; f <= f1; f++) { await p.evaluate(([t, v]) => window.render(t, v), [f / 30, v]);
    await p.screenshot({ path: `${out}/${String(f).padStart(5, '0')}.png`, omitBackground: true }); }
  await b.close(); console.log('overlay', v, f0, f1, 'done');
})();
