// Pure functions used by the publication sync. No network access here, so every
// function can be unit-tested offline (see scripts/test/).

/* ------------------------------------------------------------------ text */

export function stripAccents(s) {
  return String(s ?? '').normalize('NFKD').replace(/[̀-ͯ]/g, '');
}

/** Lowercase, accent-free, punctuation-free form used for comparing titles and names. */
export function normText(s) {
  return stripAccents(s)
    .toLowerCase()
    .replace(/<[^>]+>/g, ' ')
    .replace(/[^a-z0-9]+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
}

/** DBLP appends homonym numbers ("Syed Bahauddin Alam 0001"). Remove them. */
export function cleanAuthorName(name) {
  return String(name ?? '').replace(/\s+\d{4}$/, '').replace(/\s+/g, ' ').trim();
}

/** "Hossain, Ismail" -> "Ismail Hossain" */
export function flipName(name) {
  const n = cleanAuthorName(name);
  if (!n.includes(',')) return n;
  const [last, first] = n.split(',').map((x) => x.trim());
  return first ? `${first} ${last}` : last;
}

export function normName(name) {
  return normText(flipName(name).replace(/\./g, ' '));
}

/** Title similarity in [0,1] based on word-set overlap (Jaccard). */
export function titleSimilarity(a, b) {
  const A = new Set(normText(a).split(' ').filter((w) => w.length > 1));
  const B = new Set(normText(b).split(' ').filter((w) => w.length > 1));
  if (!A.size || !B.size) return 0;
  let inter = 0;
  for (const w of A) if (B.has(w)) inter++;
  return inter / (A.size + B.size - inter);
}

export function normDoi(doi) {
  if (!doi) return undefined;
  const d = String(doi).trim().replace(/^https?:\/\/(dx\.)?doi\.org\//i, '').replace(/^doi:/i, '').toLowerCase();
  return /^10\.\d{4,9}\/\S+$/.test(d) ? d : undefined;
}

/** Extract an arXiv id from a DOI (10.48550/arXiv.2505.18551), URL or bare id. */
export function arxivId(...vals) {
  for (const v of vals) {
    if (!v) continue;
    const m = String(v).match(/(?:arxiv[./:]|abs\/|pdf\/)(\d{4}\.\d{4,5})(v\d+)?/i) || String(v).match(/^(\d{4}\.\d{4,5})(v\d+)?$/);
    if (m) return m[1];
  }
  return undefined;
}

export function isArxivDoi(doi) {
  return /^10\.48550\/arxiv\./i.test(doi ?? '');
}

/* ------------------------------------------------------------------ ids */

const STOP = new Set(['a', 'an', 'the', 'on', 'of', 'for', 'in', 'to', 'and', 'with', 'via', 'towards', 'toward', 'using', 'from', 'by', 'when', 'is']);

/** Citation-style id: first author's family name + year + first meaningful title word. */
export function makeId(p, taken = new Set()) {
  const first = flipName(p.authors?.[0] ?? 'anon').split(' ').pop();
  const fam = normText(first).replace(/ /g, '') || 'anon';
  const word = normText(p.title).split(' ').find((w) => !STOP.has(w) && w.length > 2) ?? 'paper';
  const base = `${fam}${p.year ?? ''}${word}`.slice(0, 40);
  let id = base, i = 2;
  while (taken.has(id)) id = `${base}${i++}`;
  return id;
}

/* ------------------------------------------------------------------ source mapping */

const OA_TYPE = {
  article: 'journal', 'book-chapter': 'chapter', book: 'book', preprint: 'preprint', dissertation: 'thesis',
  report: 'report', 'proceedings-article': 'conference', proceedings: 'conference', review: 'journal', letter: 'journal',
};
const OA_SKIP = new Set(['paratext', 'erratum', 'retraction', 'peer-review', 'editorial', 'dataset', 'grant', 'standard', 'supplementary-materials', 'other']);

/** Map one OpenAlex work to a candidate record, or null if it should be ignored. */
export function fromOpenAlex(w) {
  if (!w || w.is_paratext || w.is_retracted || OA_SKIP.has(w.type)) return null;
  const src = w.primary_location?.source;
  const doi = normDoi(w.doi ?? w.ids?.doi);
  const arxiv = arxivId(w.ids?.arxiv, doi, w.primary_location?.landing_page_url);
  let type = OA_TYPE[w.type] ?? 'conference';
  if (type === 'journal' && src?.type === 'conference') type = 'conference';
  if (src?.type === 'repository' || isArxivDoi(doi)) type = 'preprint';
  const b = w.biblio ?? {};
  return {
    title: String(w.title ?? w.display_name ?? '').replace(/<[^>]+>/g, '').trim(),
    authors: (w.authorships ?? []).map((a) => flipName(a.author?.display_name ?? a.raw_author_name ?? '')).filter(Boolean),
    author_ids: (w.authorships ?? []).map((a) => ({
      name: a.author?.display_name ?? a.raw_author_name,
      openalex: a.author?.id?.replace('https://openalex.org/', ''),
      orcid: a.author?.orcid?.replace('https://orcid.org/', ''),
    })),
    year: w.publication_year,
    month: w.publication_date ? Number(w.publication_date.slice(5, 7)) || undefined : undefined,
    type,
    venue: type === 'preprint' ? 'arXiv' : src?.display_name ?? '',
    volume: b.volume ?? undefined,
    issue: b.issue ?? undefined,
    pages: b.first_page ? (b.last_page && b.last_page !== b.first_page ? `${b.first_page}-${b.last_page}` : String(b.first_page)) : undefined,
    doi: isArxivDoi(doi) ? undefined : doi,
    arxiv,
    url: w.primary_location?.landing_page_url ?? undefined,
    status: type === 'preprint' ? 'preprint' : 'published',
    source: 'openalex',
    source_id: w.id?.replace('https://openalex.org/', ''),
  };
}

/** Parse a DBLP person XML file (https://dblp.org/pid/<pid>.xml) into candidate records. */
export function fromDblpXml(xml) {
  const out = [];
  const recRe = /<(article|inproceedings|incollection|book|proceedings|phdthesis|mastersthesis)\b([^>]*)>([\s\S]*?)<\/\1>/g;
  const tag = (body, t) => [...body.matchAll(new RegExp(`<${t}\\b([^>]*)>([\\s\\S]*?)</${t}>`, 'g'))].map((m) => ({ attrs: m[1], text: decodeXml(m[2].replace(/<[^>]+>/g, '')) }));
  for (const m of xml.matchAll(recRe)) {
    const [, kind, attrs, body] = m;
    const informal = /publtype="informal"/.test(attrs);
    const key = attrs.match(/key="([^"]+)"/)?.[1];
    const authors = tag(body, 'author').map((a) => ({ name: cleanAuthorName(a.text), pid: a.attrs.match(/pid="([^"]+)"/)?.[1] }));
    const title = (tag(body, 'title')[0]?.text ?? '').replace(/\.$/, '').trim();
    const year = Number(tag(body, 'year')[0]?.text);
    const ees = tag(body, 'ee').map((e) => e.text.trim());
    const doiUrl = ees.find((e) => /doi\.org\//.test(e));
    const doi = normDoi(doiUrl);
    const journal = tag(body, 'journal')[0]?.text;
    const booktitle = tag(body, 'booktitle')[0]?.text;
    const arxiv = arxivId(doi, ...ees);
    let type = kind === 'article' ? 'journal' : kind === 'incollection' ? 'chapter' : kind === 'inproceedings' ? 'conference' : kind === 'phdthesis' ? 'thesis' : 'book';
    if (informal || journal === 'CoRR') type = 'preprint';
    if (kind === 'inproceedings' && /workshop/i.test(booktitle ?? '')) type = 'workshop';
    out.push({
      title,
      authors: authors.map((a) => a.name),
      author_ids: authors.map((a) => ({ name: a.name, dblp: a.pid })),
      year,
      type,
      venue: type === 'preprint' ? 'arXiv' : journal ?? booktitle ?? '',
      volume: type === 'preprint' ? undefined : tag(body, 'volume')[0]?.text,
      issue: tag(body, 'number')[0]?.text,
      pages: tag(body, 'pages')[0]?.text,
      doi: isArxivDoi(doi) ? undefined : doi,
      arxiv,
      url: doi ? undefined : ees[0],
      status: type === 'preprint' ? 'preprint' : 'published',
      source: 'dblp',
      source_id: key,
    });
  }
  return out;
}

function decodeXml(s) {
  return s.replace(/&amp;/g, '&').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&apos;/g, "'")
    .replace(/&#(\d+);/g, (_, n) => String.fromCodePoint(Number(n))).replace(/&#x([0-9a-f]+);/gi, (_, n) => String.fromCodePoint(parseInt(n, 16)));
}

/* ------------------------------------------------------------------ BibTeX (Google Scholar export) */

/** Minimal BibTeX parser for exports from Google Scholar, DBLP, ACM, IEEE and Zotero. */
export function parseBibtex(src) {
  const entries = [];
  let i = 0;
  while ((i = src.indexOf('@', i)) !== -1) {
    const head = src.slice(i).match(/^@(\w+)\s*\{\s*([^,\s]*)\s*,/);
    if (!head) { i++; continue; }
    const kind = head[1].toLowerCase();
    let j = i + head[0].length, depth = 1;
    const start = j;
    while (j < src.length && depth > 0) { if (src[j] === '{') depth++; else if (src[j] === '}') depth--; j++; }
    const body = src.slice(start, j - 1);
    i = j;
    if (['comment', 'string', 'preamble'].includes(kind)) continue;
    const fields = {};
    let k = 0;
    while (k < body.length) {
      const fm = body.slice(k).match(/^\s*,?\s*([\w-]+)\s*=\s*/);
      if (!fm) break;
      k += fm[0].length;
      let val = '';
      if (body[k] === '{') {
        let d = 0, s = k;
        do { if (body[k] === '{') d++; else if (body[k] === '}') d--; k++; } while (k < body.length && d > 0);
        val = body.slice(s + 1, k - 1);
      } else if (body[k] === '"') {
        const e = body.indexOf('"', k + 1); val = body.slice(k + 1, e); k = e + 1;
      } else {
        const e = body.slice(k).search(/[,\n}]/); val = body.slice(k, e === -1 ? undefined : k + e); k += e === -1 ? body.length : e;
      }
      fields[fm[1].toLowerCase()] = val.replace(/[{}]/g, '').replace(/\s+/g, ' ').trim();
    }
    entries.push({ kind, key: head[2], fields });
  }
  return entries;
}

export function fromBibtexEntry({ kind, key, fields: f }) {
  const doi = normDoi(f.doi);
  const arxiv = arxivId(f.eprint, f.journal, f.url, doi);
  let type = { article: 'journal', inproceedings: 'conference', conference: 'conference', incollection: 'chapter', inbook: 'chapter', book: 'book', phdthesis: 'thesis', mastersthesis: 'thesis', techreport: 'report' }[kind] ?? 'preprint';
  if (arxiv && (kind === 'misc' || /arxiv/i.test(f.journal ?? ''))) type = 'preprint';
  const venue = type === 'preprint' ? 'arXiv' : f.journal ?? f.booktitle ?? f.publisher ?? f.institution ?? f.school ?? '';
  return {
    title: f.title ?? '',
    authors: (f.author ?? '').split(/\s+and\s+/i).map(flipName).filter(Boolean),
    author_ids: [],
    year: Number(f.year) || undefined,
    type,
    venue,
    volume: f.volume,
    issue: f.number,
    pages: f.pages?.replace(/--/g, '-'),
    publisher: f.publisher,
    doi: isArxivDoi(doi) ? undefined : doi,
    arxiv,
    url: f.url,
    status: type === 'preprint' ? 'preprint' : 'published',
    source: 'bibtex',
    source_id: key,
  };
}

/* ------------------------------------------------------------------ inclusion */

/**
 * Decide whether a candidate belongs to the lab, using the configured lab authors.
 * Strong match: an OpenAlex id, ORCID or DBLP pid listed in sync.config.yaml.
 * Weak match: name only. Weak-only matches are flagged for review.
 */
export function matchLabAuthors(cand, labAuthors) {
  const strong = new Set();
  const weak = new Set();
  for (const a of cand.author_ids?.length ? cand.author_ids : cand.authors.map((name) => ({ name }))) {
    for (const la of labAuthors) {
      if ((la.openalex && a.openalex === la.openalex) || (la.orcid && a.orcid === la.orcid) || (la.dblp && a.dblp === la.dblp)) strong.add(la.person);
      else if (la.names.some((n) => normName(n) === normName(a.name ?? ''))) weak.add(la.person);
    }
  }
  for (const s of strong) weak.delete(s);
  return { strong: [...strong], weak: [...weak] };
}

/* ------------------------------------------------------------------ matching against existing records */

/**
 * Find the existing record a candidate corresponds to.
 * Returns { record, how, score } or null. `how` is doi | arxiv | title.
 */
export function findExisting(cand, existing) {
  const doi = normDoi(cand.doi);
  if (doi) {
    const r = existing.find((e) => normDoi(e.doi) === doi);
    if (r) return { record: r, how: 'doi', score: 1 };
  }
  if (cand.arxiv) {
    const r = existing.find((e) => e.arxiv && String(e.arxiv).replace(/v\d+$/, '') === cand.arxiv);
    if (r) return { record: r, how: 'arxiv', score: 1 };
  }
  let best = null;
  for (const e of existing) {
    if (cand.year && e.year && Math.abs(cand.year - e.year) > 1) continue;
    const s = titleSimilarity(cand.title, e.title);
    if (!best || s > best.score) best = { record: e, how: 'title', score: s };
  }
  return best && best.score >= 0.75 ? best : null;
}

const FILLABLE = ['doi', 'arxiv', 'url', 'pages', 'volume', 'issue', 'publisher', 'month'];

/**
 * Decide what to do with one candidate.
 *  - add:      a new paper
 *  - update:   an existing paper that the source can fill in (empty fields only),
 *              or a preprint that now has a published version
 *  - same:     nothing new
 *  - review:   a likely but uncertain duplicate; a person must decide
 */
export function classify(cand, existing) {
  const hit = findExisting(cand, existing);
  if (!hit) return { action: 'add' };
  const e = hit.record;
  const exact = hit.how !== 'title' || hit.score >= 0.92;
  const changes = {};

  const candPublished = cand.type !== 'preprint';
  const existingPreprint = e.type === 'preprint' || e.status === 'preprint';
  if (candPublished && existingPreprint && exact) {
    Object.assign(changes, { type: cand.type, venue: cand.venue, status: 'published', year: cand.year });
    if (cand.doi) changes.doi = cand.doi;
    if (e.arxiv == null && cand.arxiv) changes.arxiv = cand.arxiv;
    return { action: 'update', id: e.id, how: hit.how, score: hit.score, reason: 'A published version of this preprint was found.', changes };
  }
  if (!candPublished && !existingPreprint) {
    // A preprint of a paper we already list as published: only attach the arXiv id.
    if (cand.arxiv && !e.arxiv && exact) return { action: 'update', id: e.id, how: hit.how, score: hit.score, reason: 'arXiv version of a published paper.', changes: { arxiv: cand.arxiv } };
    return { action: 'same', id: e.id, how: hit.how, score: hit.score };
  }
  for (const f of FILLABLE) {
    if (cand[f] != null && cand[f] !== '' && (e[f] == null || e[f] === '')) changes[f] = cand[f];
  }
  if (!exact) return { action: 'review', id: e.id, how: hit.how, score: hit.score, reason: `Title is ${Math.round(hit.score * 100)}% similar to an existing record. Same paper, or a different version?`, changes };
  return Object.keys(changes).length
    ? { action: 'update', id: e.id, how: hit.how, score: hit.score, reason: 'Fills in fields that are empty in our record.', changes }
    : { action: 'same', id: e.id, how: hit.how, score: hit.score };
}

/** Merge candidates for the same paper coming from several sources (prefer published metadata). */
export function mergeCandidates(cands) {
  const groups = [];
  for (const c of cands) {
    const g = groups.find((g) => {
      const x = g[0];
      if (normDoi(c.doi) && normDoi(c.doi) === normDoi(x.doi)) return true;
      if (c.arxiv && c.arxiv === x.arxiv && c.type === x.type) return true;
      return c.type === x.type && Math.abs((c.year ?? 0) - (x.year ?? 0)) <= 1 && titleSimilarity(c.title, x.title) >= 0.92;
    });
    g ? g.push(c) : groups.push([c]);
  }
  return groups.map((g) => {
    const rank = (c) => ({ dblp: 0, openalex: 1, crossref: 2, bibtex: 3 }[c.source] ?? 9);
    const sorted = [...g].sort((a, b) => rank(a) - rank(b));
    const out = { ...sorted[0], sources: [...new Set(g.map((c) => c.source))] };
    for (const c of sorted.slice(1)) for (const [k, v] of Object.entries(c)) if (out[k] == null || out[k] === '') out[k] = v;
    out.author_ids = g.flatMap((c) => c.author_ids ?? []);
    return out;
  });
}

/** Turn a reviewed candidate into a publications.yaml record. */
export function toRecord(cand, taken) {
  const rec = {
    id: makeId(cand, taken),
    title: cand.title,
    authors: cand.authors,
    year: cand.year,
    ...(cand.month ? { month: cand.month } : {}),
    type: cand.type,
    venue: cand.venue || 'Unknown venue',
    ...(cand.publisher ? { publisher: cand.publisher } : {}),
    ...(cand.volume ? { volume: String(cand.volume) } : {}),
    ...(cand.issue ? { issue: String(cand.issue) } : {}),
    ...(cand.pages ? { pages: String(cand.pages) } : {}),
    status: cand.status ?? 'published',
    ...(cand.doi ? { doi: cand.doi } : {}),
    ...(cand.arxiv ? { arxiv: cand.arxiv } : {}),
    ...(cand.url && !cand.doi ? { url: cand.url } : {}),
    themes: [],
    source: cand.sources ?? [cand.source],
  };
  if (rec.status === 'published') delete rec.status;
  return rec;
}
