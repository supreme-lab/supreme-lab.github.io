#!/usr/bin/env node
/**
 * Applies the approved entries in data/sync/review.yaml to src/content/publications.yaml.
 *
 *   npm run review-publications              # apply entries marked approve: true
 *   npm run review-publications -- --list    # show what is waiting, change nothing
 *
 * Safety rules:
 *  - New papers are appended with themes: [] and the source recorded. Add themes and
 *    a summary by hand afterwards.
 *  - Updates only fill fields that are empty in the existing record, except for an
 *    approved preprint-to-published upgrade, which sets type, venue, status and DOI.
 *  - Fields named in an existing record's `locked: [...]` list are never changed.
 *  - Comments and formatting in publications.yaml are preserved.
 */
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { parseDocument, parse, stringify, isMap } from 'yaml';
import { toRecord } from './lib/pubsync.mjs';

const root = process.cwd();
const queueFile = join(root, 'data/sync/review.yaml');
const pubFile = join(root, 'src/content/publications.yaml');
if (!existsSync(queueFile)) { console.log('Nothing to review: data/sync/review.yaml does not exist. Run npm run sync-publications first.'); process.exit(0); }

const raw = readFileSync(queueFile, 'utf8');
const header = raw.match(/^(#.*\n)*/)?.[0] ?? '';
const queue = parse(raw) ?? [];
if (process.argv.includes('--list')) {
  for (const q of queue) console.log(`${q.approve ? '[x]' : '[ ]'} ${q.action.padEnd(6)} ${q.confidence.padEnd(5)} ${q.candidate.year} ${q.candidate.title}${q.existing_id ? `  -> ${q.existing_id}` : ''}`);
  console.log(`\n${queue.filter((q) => q.approve).length} of ${queue.length} approved.`);
  process.exit(0);
}

const doc = parseDocument(readFileSync(pubFile, 'utf8'));
const seq = doc.contents;
const ids = new Set(seq.items.map((m) => m.get('id')));
let added = 0, updated = 0;
const remaining = [];
for (const q of queue) {
  if (!q.approve) { remaining.push(q); continue; }
  if (q.action === 'add') {
    const rec = toRecord(q.candidate, ids);
    ids.add(rec.id);
    seq.items.push(doc.createNode(rec));
    added++;
    console.log(`added    ${rec.id}  ${rec.title}`);
  } else {
    const node = seq.items.find((m) => isMap(m) && m.get('id') === q.existing_id);
    if (!node) { console.warn(`skipped  ${q.existing_id}: not found in publications.yaml`); remaining.push(q); continue; }
    const locked = new Set(node.get('locked')?.toJSON?.() ?? []);
    const upgrade = q.changes?.status === 'published';
    for (const [k, v] of Object.entries(q.changes ?? {})) {
      if (locked.has(k)) continue;
      const cur = node.get(k);
      if (upgrade || cur == null || cur === '') node.set(k, v);
    }
    const src = node.get('source')?.toJSON?.() ?? [];
    for (const s of q.candidate.sources ?? []) if (!src.includes(s)) src.push(s);
    node.set('source', doc.createNode(src, { flow: true }));
    updated++;
    console.log(`updated  ${q.existing_id}  ${Object.keys(q.changes ?? {}).join(', ')}`);
  }
}
writeFileSync(pubFile, doc.toString({ lineWidth: 0, flowCollectionPadding: false }));
writeFileSync(queueFile, header + (remaining.length ? stringify(remaining, { lineWidth: 120 }) : '[]\n'));
console.log(`\n${added} added, ${updated} updated, ${remaining.length} left in the queue.`);
if (added) console.log('Next: give the new records themes (and a summary if you like), then run npm run validate.');
