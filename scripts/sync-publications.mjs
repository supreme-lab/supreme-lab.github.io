#!/usr/bin/env node
/**
 * Publication sync: finds papers by lab authors in DBLP and OpenAlex (plus Crossref
 * for details), compares them with src/content/publications.yaml, and writes a
 * review queue. It never edits publications.yaml itself.
 *
 *   npm run sync-publications                 # query sources, write the review queue
 *   npm run sync-publications -- --dry-run    # print the summary only, write nothing
 *   npm run sync-publications -- --since 2025 # only consider papers from 2025 on
 *
 * Then open data/sync/review.yaml, set `approve: true` on the entries you want, and run
 *   npm run review-publications
 *
 * Environment: OPENALEX_API_KEY (required for the OpenAlex source).
 * Exit codes: 0 ok, 1 configuration error, 2 every source failed.
 */
import { readFileSync, writeFileSync, mkdirSync, existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { parse, stringify } from 'yaml';
import { fromOpenAlex, fromDblpXml, matchLabAuthors, mergeCandidates, classify, normDoi, normText } from './lib/pubsync.mjs';

const root = process.cwd();
const args = process.argv.slice(2);
const dryRun = args.includes('--dry-run');
const sinceArg = args.includes('--since') ? Number(args[args.indexOf('--since') + 1]) : undefined;

const config = parse(readFileSync(join(root, 'sync.config.yaml'), 'utf8'));
if (!Array.isArray(config.authors) || !config.authors.length) fail('sync.config.yaml: list at least one author under "authors".');
const minYear = sinceArg ?? config.min_year ?? 1990;
const ua = `SUPREME-Lab-website-sync/1.0 (mailto:${config.contact_email ?? 'unknown'})`;

// Lab authors with all known names, from the people files.
const labAuthors = [];
for (const a of config.authors) {
  const f = join(root, 'src/content/people', `${a.person}.yaml`);
  if (!existsSync(f)) fail(`sync.config.yaml: no person file for "${a.person}" (${f})`);
  const p = parse(readFileSync(f, 'utf8'));
  labAuthors.push({ ...a, orcid: a.orcid ? String(a.orcid) : undefined, names: [p.name, ...(p.aliases ?? [])] });
}
// Every other lab member is matched by name only, so co-authored papers are recognised.
for (const f of readdirSync(join(root, 'src/content/people')).filter((f) => f.endsWith('.yaml'))) {
  const person = f.replace(/\.yaml$/, '');
  if (labAuthors.some((a) => a.person === person)) continue;
  const p = parse(readFileSync(join(root, 'src/content/people', f), 'utf8'));
  labAuthors.push({ person, names: [p.name, ...(p.aliases ?? [])], nameOnly: true });
}

const existing = parse(readFileSync(join(root, 'src/content/publications.yaml'), 'utf8'));
const ignore = new Set((config.ignore ?? []).map((x) => normDoi(x) ?? normText(x)));

/* ---------------------------------------------------------------- network helpers */
async function get(url, { json = true, tries = 4 } = {}) {
  // Offline mode for tests and demos: read responses from local fixture files.
  const fx = process.env.SYNC_FIXTURE_DIR;
  if (fx) {
    const name = url.includes('dblp.org') ? `dblp-${url.match(/pid\/(.+)\.xml/)[1].replace('/', '-')}.xml`
      : url.includes('openalex.org') ? 'openalex.json' : null;
    if (!name || !existsSync(join(fx, name))) throw Object.assign(new Error(`no fixture for ${url.split('?')[0]}`), { fatal: true });
    const body = readFileSync(join(fx, name), 'utf8');
    return json ? JSON.parse(body) : body;
  }
  let wait = 1000;
  for (let i = 1; i <= tries; i++) {
    try {
      const res = await fetch(url, { headers: { 'User-Agent': ua, Accept: json ? 'application/json' : '*/*' }, signal: AbortSignal.timeout(30000) });
      if (res.status === 429 || res.status >= 500) throw new Error(`HTTP ${res.status}`);
      if (!res.ok) { const e = new Error(`HTTP ${res.status} for ${url.replace(/api_key=[^&]+/, 'api_key=***')}`); e.fatal = true; throw e; }
      return json ? await res.json() : await res.text();
    } catch (e) {
      if (e.fatal || i === tries) throw e;
      log(`  retrying in ${wait / 1000}s (${e.message})`);
      await new Promise((r) => setTimeout(r, wait));
      wait *= 2;
    }
  }
}
const log = (...m) => console.log(...m);
function fail(msg, code = 1) { console.error(`error: ${msg}`); process.exit(code); }

/* ---------------------------------------------------------------- sources */
async function fromDblp() {
  const out = [];
  for (const a of labAuthors.filter((a) => a.dblp)) {
    log(`DBLP: ${a.person} (pid ${a.dblp})`);
    const xml = await get(`https://dblp.org/pid/${a.dblp}.xml`, { json: false });
    const recs = fromDblpXml(xml);
    log(`  ${recs.length} records`);
    out.push(...recs);
    await new Promise((r) => setTimeout(r, 1500)); // DBLP asks for gentle use
  }
  return out;
}

async function fromOpenAlexSource() {
  const key = process.env.OPENALEX_API_KEY;
  if (!key && !process.env.SYNC_FIXTURE_DIR) throw new Error('OPENALEX_API_KEY is not set. Get a free key at https://openalex.org/settings/api, or remove openalex from sources.');
  const out = [];
  for (const a of labAuthors.filter((a) => a.orcid || a.openalex)) {
    const filter = a.openalex ? `author.id:${a.openalex}` : `author.orcid:${a.orcid}`;
    log(`OpenAlex: ${a.person} (${filter})`);
    let cursor = '*', pages = 0;
    while (cursor && pages < 20) {
      const url = `https://api.openalex.org/works?filter=${filter},from_publication_date:${minYear}-01-01&per_page=100&cursor=${encodeURIComponent(cursor)}&api_key=${key}&mailto=${encodeURIComponent(config.contact_email ?? '')}`;
      const page = await get(url);
      for (const w of page.results ?? []) {
        const c = fromOpenAlex(w);
        if (c) out.push(c);
        // Learn this person's OpenAlex id from the ORCID so later matches are strong.
        for (const au of w.authorships ?? []) {
          if (a.orcid && au.author?.orcid?.endsWith(a.orcid)) a.openalex = au.author.id.replace('https://openalex.org/', '');
        }
      }
      cursor = page.meta?.next_cursor;
      pages++;
    }
    log(`  ${out.length} works so far`);
  }
  return out;
}

async function crossrefEnrich(cand) {
  try {
    const msg = (await get(`https://api.crossref.org/works/${encodeURIComponent(cand.doi)}?mailto=${encodeURIComponent(config.contact_email ?? '')}`, { tries: 2 })).message;
    cand.venue ||= msg['container-title']?.[0];
    cand.pages ||= msg.page;
    cand.volume ||= msg.volume;
    cand.issue ||= msg.issue;
    cand.publisher ||= msg.publisher;
    if (!cand.month && msg.issued?.['date-parts']?.[0]?.[1]) cand.month = msg.issued['date-parts'][0][1];
  } catch (e) {
    log(`  Crossref: could not enrich ${cand.doi} (${e.message})`);
  }
}

/* ---------------------------------------------------------------- run */
const sources = { dblp: fromDblp, openalex: fromOpenAlexSource };
const raw = [];
const errors = [];
for (const s of config.sources ?? ['dblp']) {
  if (!sources[s]) { errors.push(`Unknown source "${s}"`); continue; }
  try { raw.push(...(await sources[s]())); }
  catch (e) { errors.push(`${s}: ${e.message}`); console.error(`warning: ${s} failed: ${e.message}`); }
}
if (!raw.length && errors.length) fail(`every source failed:\n  ${errors.join('\n  ')}`, 2);

const candidates = mergeCandidates(raw.filter((c) => c.title && c.year >= minYear));
const queue = [];
const counts = { add: 0, update: 0, review: 0, same: 0, skipped: 0 };
for (const c of candidates) {
  if (ignore.has(normDoi(c.doi) ?? '') || ignore.has(normText(c.title))) { counts.skipped++; continue; }
  const match = matchLabAuthors(c, labAuthors);
  const strongCore = match.strong.length > 0;
  const named = match.weak.length > 0;
  if (!strongCore && !named) { counts.skipped++; continue; }
  const decision = classify(c, existing);
  counts[decision.action]++;
  if (decision.action === 'same') continue;
  if (decision.action === 'add' && c.doi && config.crossref_enrich) await crossrefEnrich(c);
  const flags = [];
  if (!strongCore) flags.push(`Author match by name only (${match.weak.join(', ')}). Confirm this is the same person.`);
  if (decision.action === 'review') flags.push(decision.reason);
  if (c.type === 'preprint') flags.push('Preprint. If a published version exists, prefer that.');
  if (!c.venue) flags.push('No venue in the source. Fill it in before approving.');
  queue.push({
    action: decision.action,
    approve: false,
    confidence: strongCore && decision.action !== 'review' ? 'high' : 'check',
    ...(decision.id ? { existing_id: decision.id, matched_by: decision.how } : {}),
    ...(decision.reason && decision.action !== 'review' ? { reason: decision.reason } : {}),
    ...(flags.length ? { flags } : {}),
    lab_authors: [...match.strong, ...match.weak],
    ...(decision.changes && Object.keys(decision.changes).length ? { changes: decision.changes } : {}),
    candidate: {
      title: c.title, authors: c.authors, year: c.year, month: c.month, type: c.type, venue: c.venue,
      volume: c.volume, issue: c.issue, pages: c.pages, publisher: c.publisher, doi: c.doi, arxiv: c.arxiv, url: c.url,
      status: c.status, sources: c.sources,
    },
  });
}

const order = { add: 0, update: 1, review: 2 };
queue.sort((a, b) => order[a.action] - order[b.action] || (b.candidate.year ?? 0) - (a.candidate.year ?? 0));
const stamp = new Date().toISOString().slice(0, 10);
const summary = `${counts.add} new, ${counts.update} updates, ${counts.review} need a decision, ${counts.same} already up to date, ${counts.skipped} skipped (no lab author or ignored).`;
log(`\n${summary}`);
if (errors.length) log(`Source problems:\n  ${errors.join('\n  ')}`);

if (dryRun) process.exit(0);
const dir = join(root, 'data/sync');
mkdirSync(dir, { recursive: true });
const header = `# Publication review queue, generated ${stamp} by npm run sync-publications.\n# ${summary}\n#\n# For each entry you want on the site, set its approve field to true.\n# You may edit the candidate fields (title, venue, type...) before approving.\n# Then run: npm run review-publications\n# Entries left unapproved are kept for the next review; delete them or add their DOI\n# or title to "ignore" in sync.config.yaml to stop seeing them.\n\n`;
const cleaned = JSON.parse(JSON.stringify(queue)); // drop undefined fields
writeFileSync(join(dir, 'review.yaml'), header + stringify(cleaned, { lineWidth: 120 }));

const report = [
  `# Publication sync report, ${stamp}`, '', summary, '',
  errors.length ? `Source problems:\n\n${errors.map((e) => `- ${e}`).join('\n')}\n` : '',
  ...['add', 'update', 'review'].map((act) => {
    const items = queue.filter((q) => q.action === act);
    if (!items.length) return '';
    const title = { add: 'New papers', update: 'Updates to existing records', review: 'Possible duplicates to decide' }[act];
    return `## ${title} (${items.length})\n\n` + items.map((q) =>
      `- **${q.candidate.title}** (${q.candidate.venue || 'no venue'}, ${q.candidate.year})` +
      (q.existing_id ? ` matches \`${q.existing_id}\` by ${q.matched_by}` : '') +
      (q.changes ? `\n  - proposed changes: ${Object.entries(q.changes).map(([k, v]) => `${k} = ${v}`).join('; ')}` : '') +
      (q.flags ? q.flags.map((f) => `\n  - ${f}`).join('') : '')).join('\n') + '\n';
  }),
].join('\n');
writeFileSync(join(dir, `report-${stamp}.md`), report);
log(`Wrote data/sync/review.yaml and data/sync/report-${stamp}.md`);
