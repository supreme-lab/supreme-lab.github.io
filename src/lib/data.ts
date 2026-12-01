import { getCollection, type CollectionEntry } from 'astro:content';
import { existsSync, readFileSync } from 'node:fs';
import { parse } from 'yaml';
import { join } from 'node:path';

export type Person = CollectionEntry<'people'>;
export type Pub = CollectionEntry<'publications'>;
export type NewsItem = CollectionEntry<'news'>;
export type Theme = CollectionEntry<'themes'>;
export type Project = CollectionEntry<'projects'>;

export const ROLE_LABEL: Record<Person['data']['role'], string> = {
  pi: 'Director and Principal Investigator',
  postdoc: 'Postdoctoral researcher',
  phd: 'Ph.D. student',
  ms: 'M.S. student',
  undergrad: 'Undergraduate researcher',
  visiting: 'Visiting researcher',
};
export const ROLE_GROUP: Record<Person['data']['role'], string> = {
  pi: 'Director',
  postdoc: 'Postdoctoral researchers',
  phd: 'Ph.D. students',
  ms: 'M.S. students',
  undergrad: 'Undergraduate researchers',
  visiting: 'Visiting researchers',
};
export const ROLE_ORDER: Person['data']['role'][] = ['pi', 'postdoc', 'phd', 'ms', 'undergrad', 'visiting'];

export const TYPE_LABEL: Record<Pub['data']['type'], string> = {
  journal: 'Journal article',
  conference: 'Conference paper',
  symposium: 'Symposium paper',
  workshop: 'Workshop paper',
  chapter: 'Book chapter',
  book: 'Book',
  poster: 'Poster or abstract',
  preprint: 'Preprint',
  report: 'Technical report',
  thesis: 'Thesis',
};

export const NEWS_LABEL: Record<NewsItem['data']['category'], string> = {
  publication: 'Publication',
  award: 'Award',
  grant: 'Grant',
  people: 'People',
  talk: 'Talk',
  media: 'Media',
  service: 'Service',
  event: 'Event',
  announcement: 'Announcement',
};

const norm = (s: string) =>
  s
    .normalize('NFKD')
    .replace(/[̀-ͯ]/g, '')
    .toLowerCase()
    .replace(/[^a-z ]/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();

let peopleCache: Person[] | null = null;
export async function getPeople(): Promise<Person[]> {
  if (!peopleCache) {
    peopleCache = (await getCollection('people', (p) => p.data.visible)).sort(
      (a, b) => ROLE_ORDER.indexOf(a.data.role) - ROLE_ORDER.indexOf(b.data.role) || a.data.order - b.data.order || a.data.name.localeCompare(b.data.name),
    );
  }
  return peopleCache;
}

/** Map normalized author name -> person id, built from each person's name and aliases. */
export async function getAuthorIndex(): Promise<Map<string, string>> {
  const index = new Map<string, string>();
  for (const p of await getPeople()) {
    for (const n of [p.data.name, ...p.data.aliases]) index.set(norm(n), p.id);
  }
  return index;
}

export function personForAuthor(index: Map<string, string>, author: string): string | undefined {
  return index.get(norm(author));
}

let pubCache: Pub[] | null = null;
export async function getPublications(): Promise<Pub[]> {
  if (!pubCache) {
    // Within a year: peer-reviewed work before preprints, then newest month first, then journals and conferences first.
    const statusRank = (p: Pub) => (p.data.status === 'preprint' || p.data.type === 'preprint' ? 1 : 0);
    const typeRank = (p: Pub) => ['journal', 'conference', 'symposium', 'workshop', 'chapter', 'book', 'poster', 'report', 'thesis', 'preprint'].indexOf(p.data.type);
    pubCache = (await getCollection('publications', (p) => !p.data.hidden)).sort(
      (a, b) =>
        b.data.year - a.data.year ||
        statusRank(a) - statusRank(b) ||
        (b.data.month ?? 0) - (a.data.month ?? 0) ||
        Number(b.data.featured) - Number(a.data.featured) ||
        typeRank(a) - typeRank(b) ||
        a.data.title.localeCompare(b.data.title),
    );
  }
  return pubCache;
}

export async function pubsForPerson(personId: string): Promise<Pub[]> {
  const idx = await getAuthorIndex();
  return (await getPublications()).filter((p) => p.data.authors.some((a) => personForAuthor(idx, a) === personId));
}

export async function pubsForTheme(themeId: string): Promise<Pub[]> {
  return (await getPublications()).filter((p) => (p.data.themes as string[]).includes(themeId));
}

let newsOrder: Map<string, number> | null = null;
/** News sorted by year (newest first); within a year, items keep their order in news.yaml. */
export async function getNews(): Promise<NewsItem[]> {
  if (!newsOrder) {
    const raw = parse(readFileSync(join(process.cwd(), 'src/content/news.yaml'), 'utf8')) as { id: string }[];
    newsOrder = new Map(raw.map((r, i) => [String(r.id), i]));
  }
  const pos = (n: NewsItem) => newsOrder!.get(n.id) ?? 0;
  return (await getCollection('news')).sort((a, b) => b.data.date.slice(0, 4).localeCompare(a.data.date.slice(0, 4)) || pos(a) - pos(b));
}

export async function getThemes(): Promise<Theme[]> {
  return (await getCollection('themes')).sort((a, b) => a.data.order - b.data.order);
}

export async function getProjects(): Promise<Project[]> {
  return (await getCollection('projects')).sort((a, b) => a.data.order - b.data.order);
}

/** Lab members who authored any of the given publications, PI first. */
export async function membersOf(pubs: Pub[]): Promise<Person[]> {
  const idx = await getAuthorIndex();
  const ids = new Set<string>();
  for (const p of pubs) for (const a of p.data.authors) {
    const id = personForAuthor(idx, a);
    if (id) ids.add(id);
  }
  return (await getPeople()).filter((p) => ids.has(p.id));
}

const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
const MONTHS_LONG = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];

/** "2026" -> "2026", "2026-05" -> "May 2026", "2023-10-12" -> "12 Oct 2023" */
export function formatDate(d: string, long = false): string {
  const [y, m, day] = d.split('-');
  if (!m) return y;
  const mon = (long ? MONTHS_LONG : MONTHS)[Number(m) - 1];
  return day ? `${Number(day)} ${mon} ${y}` : `${mon} ${y}`;
}

export function venueLabel(p: Pub): string {
  return p.data.venue_short ?? (p.data.type === 'preprint' ? `${p.data.venue} ${p.data.year}` : `${p.data.venue}, ${p.data.year}`);
}

export function statusLabel(p: Pub): string | undefined {
  return { accepted: 'Accepted, to appear', 'under-review': 'Under review', preprint: 'Preprint', published: undefined }[p.data.status];
}

/** Path of a person's photo if the file exists in public/, otherwise undefined (the UI shows initials). */
export function photoPath(person: Person): string | undefined {
  const f = person.data.photo;
  if (!f) return undefined;
  return existsSync(join(process.cwd(), 'public/images/people', f)) ? `/images/people/${f}` : undefined;
}

export function galleryPath(file: string): string | undefined {
  return existsSync(join(process.cwd(), 'public/images/gallery', file)) ? `/images/gallery/${file}` : undefined;
}

export function initials(name: string): string {
  const parts = name.replace(/^(Dr\.|Md\.?)\s+/i, '').split(/\s+/);
  return ((parts[0]?.[0] ?? '') + (parts.length > 1 ? parts[parts.length - 1][0] : '')).toUpperCase();
}

export function grantPeriod(start?: string, end?: string): string {
  if (!start) return '';
  const s = start.slice(0, 4);
  const e = end?.slice(0, 4);
  return e && e !== s ? `${s}–${e}` : s;
}

export function money(n: number): string {
  return '$' + n.toLocaleString('en-US');
}

/**
 * Where a publication's figure is served from: a full URL as given, or a file in
 * public/images/publications/. Returns undefined when the file is missing, so a typo
 * hides the figure instead of showing a broken image (validate-content reports it).
 */
export function figurePath(p: Pub): string | undefined {
  const f = p.data.figure;
  if (!f) return undefined;
  if (/^https?:\/\//.test(f)) return f;
  return existsSync(join(process.cwd(), 'public/images/publications', f)) ? `/images/publications/${f}` : undefined;
}

/** Theme lookup by id, for coloring chips and dots. */
export async function themeMap(): Promise<Map<string, Theme>> {
  return new Map((await getThemes()).map((t) => [t.id, t]));
}
