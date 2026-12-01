#!/usr/bin/env node
/**
 * One-time helper: copies people photos and gallery photos from the legacy lab site
 * into public/images/. Run it on your own computer (the old site must be reachable):
 *
 *   npm run fetch-legacy-images
 *
 * Existing files are not overwritten. Photos are downloaded as they are; for faster
 * pages, resize portraits to about 800 px tall before committing (see docs/MAINTENANCE.md).
 */
import { readFileSync, readdirSync, writeFileSync, existsSync, mkdirSync } from 'node:fs';
import { join } from 'node:path';
import { parse } from 'yaml';

const LEGACY = 'https://www.cs.utep.edu/stalukder/supremelab/wp-content/uploads';
const root = process.cwd();
const jobs = [];
for (const f of readdirSync(join(root, 'src/content/people')).filter((f) => f.endsWith('.yaml'))) {
  const p = parse(readFileSync(join(root, 'src/content/people', f), 'utf8'));
  if (p.photo) jobs.push({ url: `${LEGACY}/${p.role === "pi" ? "people" : "student"}/${p.photo}`, out: join(root, 'public/images/people', p.photo) });
}
for (const g of parse(readFileSync(join(root, 'src/content/gallery.yaml'), 'utf8')) ?? []) {
  jobs.push({ url: `${LEGACY}/events/${g.file}`, out: join(root, 'public/images/gallery', g.file) });
}
mkdirSync(join(root, 'public/images/people'), { recursive: true });
mkdirSync(join(root, 'public/images/gallery'), { recursive: true });
let ok = 0, skipped = 0, failed = 0;
for (const j of jobs) {
  if (existsSync(j.out)) { skipped++; continue; }
  try {
    const res = await fetch(j.url, { signal: AbortSignal.timeout(30000) });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    writeFileSync(j.out, Buffer.from(await res.arrayBuffer()));
    ok++;
    console.log(`saved   ${j.out.replace(root + '/', '')}`);
  } catch (e) {
    failed++;
    console.error(`failed  ${j.url} (${e.message})`);
  }
}
console.log(`\n${ok} downloaded, ${skipped} already present, ${failed} failed.`);
