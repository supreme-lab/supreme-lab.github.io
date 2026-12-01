import { test } from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { parse } from 'yaml';
import {
  normDoi, arxivId, flipName, cleanAuthorName, titleSimilarity, makeId, fromOpenAlex, fromDblpXml,
  parseBibtex, fromBibtexEntry, matchLabAuthors, findExisting, classify, mergeCandidates, toRecord,
} from '../lib/pubsync.mjs';

const fx = (f) => readFileSync(new URL(`./fixtures/${f}`, import.meta.url), 'utf8');
const existing = parse(readFileSync(new URL('../../src/content/publications.yaml', import.meta.url), 'utf8'));
const lab = [
  { person: 'sajedul-talukder', orcid: '0000-0001-8054-9770', dblp: '203/0239', names: ['Sajedul Talukder', 'Sajedul Rahim Talukder'] },
  { person: 'ismail-hossain', names: ['Ismail Hossain'] },
];

test('DOI and arXiv normalisation', () => {
  assert.equal(normDoi('https://doi.org/10.1145/3408040'), '10.1145/3408040');
  assert.equal(normDoi('doi:10.1145/ABC'), '10.1145/abc');
  assert.equal(normDoi('not a doi'), undefined);
  assert.equal(arxivId('https://doi.org/10.48550/arXiv.2505.18551'), '2505.18551');
  assert.equal(arxivId('https://arxiv.org/abs/2604.08608v2'), '2604.08608');
});

test('author names', () => {
  assert.equal(flipName('Hossain, Ismail'), 'Ismail Hossain');
  assert.equal(cleanAuthorName('Syed Bahauddin Alam 0001'), 'Syed Bahauddin Alam');
});

test('title similarity tolerates punctuation and case', () => {
  assert.ok(titleSimilarity('User awareness and defenses against sockpuppet friend invitations in Facebook.', 'User Awareness and Defenses Against Sockpuppet Friend Invitations in Facebook') > 0.99);
  assert.ok(titleSimilarity('Federated learning for X-rays', 'Privacy risk in social networks') < 0.2);
});

test('DBLP XML parsing', () => {
  const recs = fromDblpXml(fx('dblp-203-0239.xml'));
  assert.equal(recs.length, 4);
  const scale = recs[0];
  assert.equal(scale.type, 'conference');
  assert.equal(scale.doi, '10.1109/compsac61105.2024.00112');
  assert.equal(scale.title.endsWith('.'), false);
  assert.ok(scale.authors.includes('Syed Bahauddin'));
  const pre = recs[1];
  assert.equal(pre.type, 'preprint');
  assert.equal(pre.arxiv, '2699.00001');
  assert.equal(pre.doi, undefined);
});

test('OpenAlex mapping skips errata and marks repository items as preprints', () => {
  const ws = JSON.parse(fx('openalex.json')).results;
  assert.equal(fromOpenAlex(ws[2]), null);
  const c = fromOpenAlex(ws[0]);
  assert.equal(c.type, 'preprint');
  assert.equal(c.arxiv, '2699.00001');
  assert.equal(c.author_ids[1].orcid, '0000-0001-8054-9770');
  assert.equal(fromOpenAlex(ws[1]).pages, '10-20');
});

test('lab-author matching: identifiers are strong, names are weak', () => {
  const ws = JSON.parse(fx('openalex.json')).results;
  const a = matchLabAuthors(fromOpenAlex(ws[0]), lab);
  assert.deepEqual(a.strong, ['sajedul-talukder']);
  assert.deepEqual(a.weak, ['ismail-hossain']);
  const b = matchLabAuthors(fromOpenAlex(ws[1]), lab);
  assert.deepEqual(b.strong, []); // same name, different OpenAlex id and no ORCID: flagged, not trusted
  assert.deepEqual(b.weak, ['sajedul-talukder']);
});

test('existing papers are found by DOI, arXiv id, or title', () => {
  const recs = fromDblpXml(fx('dblp-203-0239.xml'));
  assert.equal(findExisting(recs[0], existing).record.id, 'puppala2024scale');
  assert.equal(findExisting(recs[2], existing).record.id, 'talukder2022sockpuppet');
  assert.equal(findExisting(recs[1], existing), null);
});

test('classification: new, unchanged, and preprint upgraded to published', () => {
  const recs = fromDblpXml(fx('dblp-203-0239.xml'));
  assert.equal(classify(recs[1], existing).action, 'add');
  assert.equal(classify(recs[2], existing).action, 'same');
  const up = classify(recs[3], existing);
  assert.equal(up.action, 'update');
  assert.equal(up.id, 'hossain2026artofjailbreak');
  assert.equal(up.changes.status, 'published');
  assert.equal(up.changes.doi, '10.9999/example.2026.1');
});

test('duplicates across sources merge into one candidate', () => {
  const d = fromDblpXml(fx('dblp-203-0239.xml'));
  const o = JSON.parse(fx('openalex.json')).results.map(fromOpenAlex).filter(Boolean);
  const merged = mergeCandidates([...d, ...o]);
  const bench = merged.filter((m) => m.title.startsWith('A Brand New Benchmark'));
  assert.equal(bench.length, 1);
  assert.deepEqual(bench[0].sources.sort(), ['dblp', 'openalex']);
});

test('BibTeX import (Google Scholar export)', () => {
  const entries = parseBibtex(fx('scholar.bib')).map(fromBibtexEntry);
  assert.equal(entries.length, 2);
  assert.equal(entries[0].authors[0], 'Ismail Hossain');
  assert.equal(entries[0].pages, '596-609');
  assert.equal(classify(entries[0], existing).id, 'hossain2024visualicwsm');
  assert.equal(entries[1].title, 'A Future Paper on Privacy Risk Scores');
  assert.equal(classify(entries[1], existing).action, 'add');
});

test('new records get unique, readable ids and no invented fields', () => {
  const taken = new Set(existing.map((e) => e.id));
  const rec = toRecord({ title: 'The Misattribution Gap Revisited', authors: ['Tanzim Ahad'], year: 2026, type: 'conference', venue: 'X', source: 'dblp' }, taken);
  assert.equal(rec.id, 'ahad2026misattribution2');
  assert.deepEqual(rec.themes, []);
  assert.equal(rec.summary, undefined);
  assert.equal(makeId({ title: 'On the Safety of Agents', authors: ['Ismail Hossain'], year: 2027 }), 'hossain2027safety');
});
