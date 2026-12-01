#!/usr/bin/env node
// Verifies every internal link and image in the built site points to a page or file
// that exists, including #anchors. Runs after `astro build`.
//   node scripts/check-links.mjs [distDir]
import { readFileSync, readdirSync, statSync, existsSync } from 'node:fs';
import { join, relative } from 'node:path';

const dist = process.argv[2] || 'dist';
const base = (process.env.BASE_PATH || '/').replace(/\/?$/, '/');
const files = [];
(function walk(d) { for (const f of readdirSync(d)) { const p = join(d, f); statSync(p).isDirectory() ? walk(p) : files.push(p); } })(dist);
const html = files.filter((f) => f.endsWith('.html'));
const ids = new Map();
const idOf = (f) => { if (!ids.has(f)) ids.set(f, new Set([...readFileSync(f, 'utf8').matchAll(/\sid="([^"]+)"/g)].map((m) => m[1]))); return ids.get(f); };

let broken = 0, checked = 0;
for (const f of html) {
  const src = readFileSync(f, 'utf8');
  for (const m of src.matchAll(/\s(?:href|src)="([^"]+)"/g)) {
    let url = m[1].replace(/&amp;/g, '&');
    if (/^(https?:|mailto:|tel:|data:|javascript:)/.test(url)) continue;
    checked++;
    const [pathPart, hash] = url.split('#');
    const path = pathPart.split('?')[0];
    let target = f;
    if (path) {
      if (!path.startsWith(base)) { console.error(`${relative(dist, f)}: link outside base path: ${url}`); broken++; continue; }
      const rel = decodeURIComponent(path.slice(base.length));
      const cand = [join(dist, rel), join(dist, rel, 'index.html')];
      target = cand.find((c) => existsSync(c) && statSync(c).isFile());
      if (!target) { console.error(`${relative(dist, f)}: broken link ${url}`); broken++; continue; }
    }
    if (hash && target.endsWith('.html') && !idOf(target).has(hash)) { console.error(`${relative(dist, f)}: missing anchor ${url}`); broken++; }
  }
}
console.log(`Checked ${checked} internal links in ${html.length} pages: ${broken} broken.`);
process.exit(broken ? 1 : 0);
