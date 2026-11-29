import { readFileSync, writeFileSync } from 'node:fs';
const b64 = f => readFileSync(f).toString('base64');
let h = readFileSync('template.html', 'utf8')
  .replace('__ARCHIVO__', b64('fonts/archivo-black.woff2'))
  .replace('__SERIF__', b64('fonts/instrument-serif-italic.woff2'))
  .replace('__MONO__', b64('fonts/jetbrains-mono.woff2'));
h = h.replace('__GSAP__', () => readFileSync('gsap.min.js', 'utf8'));
writeFileSync('index.html', h); console.log('index.html', h.length);
