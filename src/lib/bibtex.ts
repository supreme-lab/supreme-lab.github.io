import type { Pub } from './data';

const latex = (s: string) => s.replace(/([&%$#_])/g, '\\$1');

function citeKey(p: Pub): string {
  return p.id;
}

/** Generate a BibTeX record from a publication entry. A hand-written `bibtex` field wins. */
export function toBibtex(p: Pub): string {
  const d = p.data;
  if (d.bibtex) return d.bibtex.trim();
  const kind =
    d.type === 'journal' ? 'article'
    : d.type === 'chapter' ? 'incollection'
    : d.type === 'book' ? 'book'
    : d.type === 'report' ? 'techreport'
    : d.type === 'thesis' ? 'phdthesis'
    : d.type === 'preprint' ? 'misc'
    : 'inproceedings';
  const f: [string, string | undefined][] = [
    ['title', `{${latex(d.title)}}`],
    ['author', d.authors.join(' and ')],
    [kind === 'article' ? 'journal' : kind === 'techreport' ? 'institution' : kind === 'misc' ? 'howpublished' : 'booktitle', kind === 'misc' && d.arxiv ? `arXiv preprint arXiv:${d.arxiv}` : latex(d.venue)],
    ['year', String(d.year)],
    ['volume', d.volume],
    ['number', d.issue],
    ['pages', d.pages?.replace(/-/g, '--')],
    ['publisher', d.publisher ? latex(d.publisher) : undefined],
    ['doi', d.doi],
    ['eprint', d.arxiv],
    ['archivePrefix', d.arxiv ? 'arXiv' : undefined],
    ['url', d.doi ? `https://doi.org/${d.doi}` : d.url ?? (d.arxiv ? `https://arxiv.org/abs/${d.arxiv}` : undefined)],
    ['note', d.status === 'accepted' ? 'To appear' : undefined],
  ];
  const body = f
    .filter(([, v]) => v)
    .map(([k, v]) => `  ${k} = {${v}}`)
    .join(',\n');
  return `@${kind}{${citeKey(p)},\n${body}\n}`;
}
