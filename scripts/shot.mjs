// Visual check: node scripts/shot.mjs <url> <outdir>
// Run from a directory where `playwright` resolves (e.g. ~/career-ops).
import { chromium } from 'playwright';
const [url, out] = [process.argv[2], process.argv[3] || '.'];
const b = await chromium.launch();
for (const scheme of ['light', 'dark']) {
  for (const [name, width, height] of [['desktop', 1440, 900], ['mobile', 390, 844]]) {
    const ctx = await b.newContext({ viewport: { width, height }, colorScheme: scheme, reducedMotion: 'reduce', deviceScaleFactor: name === 'mobile' ? 2 : 1 });
    const p = await ctx.newPage();
    const errs = [];
    p.on('console', m => m.type() === 'error' && errs.push(m.text()));
    p.on('pageerror', e => errs.push(String(e)));
    await p.goto(url, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    const overflow = await p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    await p.screenshot({ path: `${out}/${name}-${scheme}.png`, fullPage: true });
    await p.screenshot({ path: `${out}/${name}-${scheme}-fold.png` });
    console.log(name, scheme, 'overflow', overflow, errs.length ? errs : '');
    await ctx.close();
  }
}
await b.close();
