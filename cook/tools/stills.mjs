// cook: one PNG per shot time from a seekFrame page.  node cook/tools/stills.mjs <page.html> <outDir> t1,t2,...
import { createRequire } from 'node:module';
import { mkdirSync } from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const { chromium } = createRequire('/opt/node-tools/node_modules/')('playwright');
const [, , html, outDir, times] = process.argv;
mkdirSync(outDir, { recursive: true });
const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
const probe = await b.newPage(); await probe.goto(pathToFileURL(path.resolve(html)).href + '?render');
await probe.waitForFunction(() => window.VIDEO && typeof window.seek === 'function'); const V = await probe.evaluate(() => window.VIDEO); await probe.close();
const p = await b.newPage({ viewport: { width: V.w, height: V.h } });
await p.goto(pathToFileURL(path.resolve(html)).href + '?render');
await p.waitForFunction(() => typeof window.seek === 'function');
const ts = times.split(',').map(Number);
for (let i = 0; i < ts.length; i++) { await p.evaluate(t => window.seek(t), ts[i]); await p.screenshot({ path: `${outDir}/S${String(i + 1).padStart(2, '0')}.png` }); }
await b.close(); console.log(`${ts.length} images → ${outDir}`);
