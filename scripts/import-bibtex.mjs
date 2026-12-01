#!/usr/bin/env node
/**
 * Google Scholar has no public API, so the site does not scrape it. Instead, export
 * BibTeX from Scholar (select papers on your profile, Export, BibTeX) or from any
 * reference manager, and feed the file to this script. Papers go into the same
 * review queue as the automatic sync.
 *
 *   npm run import-bibtex -- path/to/citations.bib
 */
import { readFileSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { parse, stringify } from 'yaml';
import { parseBibtex, fromBibtexEntry, classify, matchLabAuthors } from './lib/pubsync.mjs';
import { readdirSync } from 'node:fs';

const root = process.cwd();
const file = process.argv[2];
if (!file || !existsSync(file)) { console.error('usage: npm run import-bibtex -- path/to/file.bib'); process.exit(1); }
const existing = parse(readFileSync(join(root, 'src/content/publications.yaml'), 'utf8'));
const labAuthors = readdirSync(join(root, 'src/content/people')).filter((f) => f.endsWith('.yaml')).map((f) => {
  const p = parse(readFileSync(join(root, 'src/content/people', f), 'utf8'));
  return { person: f.replace(/\.yaml$/, ''), names: [p.name, ...(p.aliases ?? [])] };
});
const entries = parseBibtex(readFileSync(file, 'utf8')).map(fromBibtexEntry).filter((c) => c.title && c.year);
const queueFile = join(root, 'data/sync/review.yaml');
const queue = existsSync(queueFile) ? parse(readFileSync(queueFile, 'utf8')) ?? [] : [];
let n = 0;
for (const c of entries) {
  const d = classify(c, existing);
  if (d.action === 'same') continue;
  const m = matchLabAuthors(c, labAuthors);
  queue.push({
    action: d.action, approve: false, confidence: 'check',
    ...(d.id ? { existing_id: d.id, matched_by: d.how } : {}),
    flags: [`Imported from ${file}.`, ...(m.weak.length ? [] : ['No lab member recognised in the author list.'])],
    lab_authors: m.weak,
    ...(d.changes && Object.keys(d.changes).length ? { changes: d.changes } : {}),
    candidate: JSON.parse(JSON.stringify({ ...c, sources: ['bibtex'], author_ids: undefined, source: undefined, source_id: undefined })),
  });
  n++;
}
mkdirSync(join(root, 'data/sync'), { recursive: true });
writeFileSync(queueFile, `# Publication review queue. Set approve: true, then run npm run review-publications.\n\n${stringify(queue, { lineWidth: 120 })}`);
console.log(`${entries.length} BibTeX entries read, ${n} added to data/sync/review.yaml (the rest are already on the site).`);
