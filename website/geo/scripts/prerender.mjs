// PopupPush — prerender after `vite build`
// Saves the fully rendered HTML of each route into dist/, so search engines and
// AI crawlers (which usually do not run JavaScript) read the real page content.
// Usage:  node scripts/prerender.mjs        (after `vite build`)
// Needs:  npm i -D playwright  &&  npx playwright install chromium
import { createServer } from 'node:http';
import { readFile, writeFile, mkdir, stat } from 'node:fs/promises';
import { join, extname, dirname } from 'node:path';
import { chromium } from 'playwright';

const DIST = process.env.DIST_DIR || 'dist';
// Every public route. Add new pages here (e.g. answer pages).
const ROUTES = (process.env.ROUTES || '/,/en/,/privacy').split(',');
const PORT = 4789;
const MIN_TEXT = 300; // a route must render at least this many characters of text

const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css',
  '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp',
  '.ico': 'image/x-icon', '.json': 'application/json', '.woff2': 'font/woff2', '.txt': 'text/plain; charset=utf-8',
  '.xml': 'application/xml', '.mp4': 'video/mp4' };

const template = await readFile(join(DIST, 'index.html'), 'utf8'); // SPA shell, kept untouched in memory
const keepScripts = new Set([...template.matchAll(/<script[^>]*\bsrc="([^"]+)"/g)].map(m => m[1]));

// Static server with SPA fallback that always serves the ORIGINAL shell.
const server = createServer(async (req, res) => {
  const path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  const file = join(DIST, path);
  try {
    if ((await stat(file)).isFile()) {
      res.writeHead(200, { 'content-type': TYPES[extname(file)] || 'application/octet-stream' });
      return res.end(await readFile(file));
    }
  } catch {}
  res.writeHead(200, { 'content-type': TYPES['.html'] });
  res.end(template);
});
await new Promise(r => server.listen(PORT, r));

const browser = await chromium.launch();
const page = await browser.newPage();
let failed = false;
const results = [];
for (const route of ROUTES) {
  await page.goto(`http://localhost:${PORT}${route}`, { waitUntil: 'networkidle' });
  await page.waitForFunction(n => document.body.innerText.trim().length >= n, MIN_TEXT, { timeout: 15000 })
    .catch(() => {});
  const html = await page.evaluate((keep) => {
    // Drop scripts the app injected at runtime (analytics etc.); keep the build's own + JSON-LD.
    document.querySelectorAll('script').forEach(s => {
      const src = s.getAttribute('src');
      if (s.type === 'application/ld+json') return;
      if (src && keep.includes(src)) return;
      if (!src && s.closest('head') && s.type === 'module') return;
      s.remove();
    });
    // <details> answers must stay readable: crawlers read them whether open or not.
    document.documentElement.setAttribute('data-prerendered', 'true');
    return '<!doctype html>\n' + document.documentElement.outerHTML;
  }, [...keepScripts]);
  const text = html.replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, '')
                   .replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ').trim();
  if (text.length < MIN_TEXT) { failed = true; results.push(`FAIL ${route}: only ${text.length} chars`); continue; }
  const out = join(DIST, route.endsWith('/') ? route : route + '/', 'index.html');
  await mkdir(dirname(out), { recursive: true });
  await writeFile(out, html);
  if (route !== '/' && !route.endsWith('/')) await writeFile(join(DIST, route + '.html'), html);
  results.push(`OK   ${route} -> ${out} (${text.length} chars of text)`);
}
await browser.close();
server.close();
console.log(results.join('\n'));
if (failed) process.exit(1);
