#!/usr/bin/env node
// Checks the content files for problems the schema cannot see: broken references
// between files, duplicate papers, and missing photos. Runs before every build.
//   npm run validate
// Exits with code 1 on errors. Warnings are printed but do not stop the build.
import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { parse } from 'yaml';

const root = process.cwd();
const C = join(root, 'src/content');
const errors = [];
const warnings = [];

function load(path) {
  try {
    return parse(readFileSync(path, 'utf8'), { prettyErrors: true, uniqueKeys: true });
  } catch (e) {
    errors.push(`${path.replace(root + '/', '')}: YAML error: ${e.message.split('\n')[0]}`);
    return null;
  }
}
function frontmatter(path) {
  const m = readFileSync(path, 'utf8').match(/^---\n([\s\S]*?)\n---/);
  if (!m) { errors.push(`${path}: missing front matter`); return {}; }
  try { return parse(m[1]); } catch (e) { errors.push(`${path.replace(root + '/', '')}: front matter YAML error: ${e.message.split('\n')[0]}`); return {}; }
}

const pubs = load(join(C, 'publications.yaml')) ?? [];
const news = load(join(C, 'news.yaml')) ?? [];
const grants = load(join(C, 'grants.yaml')) ?? [];
const resources = load(join(C, 'resources.yaml')) ?? [];
const gallery = load(join(C, 'gallery.yaml')) ?? [];
load(join(C, 'openings.yaml'));
load(join(C, 'site.yaml'));
const people = Object.fromEntries(readdirSync(join(C, 'people')).filter((f) => f.endsWith('.yaml')).map((f) => [f.replace(/\.yaml$/, ''), load(join(C, 'people', f)) ?? {}]));
const projects = Object.fromEntries(readdirSync(join(C, 'projects')).filter((f) => f.endsWith('.md')).map((f) => [f.replace(/\.md$/, ''), frontmatter(join(C, 'projects', f))]));
const themes = readdirSync(join(C, 'themes')).filter((f) => f.endsWith('.md')).map((f) => f.replace(/\.md$/, ''));

const pubIds = new Set();
const dois = new Map();
const titles = new Map();
const normTitle = (t) => String(t).toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
for (const p of pubs) {
  if (!p?.id) { errors.push(`publications.yaml: an entry has no id (title: ${p?.title})`); continue; }
  if (pubIds.has(p.id)) errors.push(`publications.yaml: duplicate id "${p.id}"`);
  pubIds.add(p.id);
  if (p.doi) {
    const d = String(p.doi).toLowerCase();
    if (dois.has(d)) errors.push(`publications.yaml: DOI ${p.doi} is used by both "${dois.get(d)}" and "${p.id}"`);
    dois.set(d, p.id);
  }
  const key = normTitle(p.title) + '|' + p.type;
  if (titles.has(key)) warnings.push(`publications.yaml: "${p.id}" and "${titles.get(key)}" have the same title and type. Check for a duplicate.`);
  titles.set(key, p.id);
  for (const t of p.themes ?? []) if (!themes.includes(t)) errors.push(`publications.yaml: "${p.id}" uses unknown theme "${t}"`);
  if (p.figure) {
    if (!/^https?:\/\//.test(p.figure) && !existsSync(join(root, 'public/images/publications', p.figure)))
      errors.push(`publications.yaml: "${p.id}" has figure "${p.figure}" but public/images/publications/${p.figure} does not exist`);
    if (!p.figure_alt) errors.push(`publications.yaml: "${p.id}" has a figure but no figure_alt (describe the figure for screen-reader users)`);
  }
}

for (const n of news) {
  for (const id of n.publications ?? []) if (!pubIds.has(id)) errors.push(`news.yaml: "${n.id}" refers to unknown publication "${id}"`);
  for (const id of n.people ?? []) if (!people[id]) errors.push(`news.yaml: "${n.id}" refers to unknown person "${id}"`);
}
const grantIds = new Set(grants.map((g) => g.id));
for (const [id, p] of Object.entries(projects)) {
  for (const x of p.publications ?? []) if (!pubIds.has(x)) errors.push(`projects/${id}.md: unknown publication "${x}"`);
  for (const x of p.people ?? []) if (!people[x]) errors.push(`projects/${id}.md: unknown person "${x}"`);
  for (const x of p.grants ?? []) if (!grantIds.has(x)) errors.push(`projects/${id}.md: unknown grant "${x}"`);
  for (const t of p.themes ?? []) if (!themes.includes(t)) errors.push(`projects/${id}.md: unknown theme "${t}"`);
}
for (const r of resources) if (r.publication && !pubIds.has(r.publication)) errors.push(`resources.yaml: "${r.id}" refers to unknown publication "${r.publication}"`);

const missingPhotos = [];
for (const [id, p] of Object.entries(people)) {
  for (const t of p.themes ?? []) if (!themes.includes(t)) errors.push(`people/${id}.yaml: unknown theme "${t}"`);
  if (p.photo && !existsSync(join(root, 'public/images/people', p.photo))) missingPhotos.push(id);
  if (p.status === 'alumni' && !p.current_position && ['phd', 'postdoc'].includes(p.role)) warnings.push(`people/${id}.yaml: alumni record has no current_position`);
}
if (missingPhotos.length) warnings.push(`${missingPhotos.length} people have a photo set but the file is missing in public/images/people (initials are shown instead). Run: npm run fetch-legacy-images`);
const missingGallery = gallery.filter((g) => !existsSync(join(root, 'public/images/gallery', g.file))).length;
if (missingGallery) warnings.push(`${missingGallery} gallery photos are missing in public/images/gallery and will not be shown.`);

// Lab members with no matching author name: often a sign of a spelling variant that needs an alias.
const allAuthors = new Set(pubs.flatMap((p) => p.authors ?? []).map((a) => a.toLowerCase()));
for (const [id, p] of Object.entries(people)) {
  if (['phd', 'pi', 'postdoc'].includes(p.role) && ![p.name, ...(p.aliases ?? [])].some((n) => allAuthors.has(String(n).toLowerCase())))
    warnings.push(`people/${id}.yaml: no publication lists "${p.name}" as an author. If they publish under another spelling, add it to aliases.`);
}

for (const w of warnings) console.warn(`warning  ${w}`);
for (const e of errors) console.error(`ERROR    ${e}`);
console.log(`Checked ${pubs.length} publications, ${Object.keys(people).length} people, ${news.length} news items, ${Object.keys(projects).length} projects: ${errors.length} errors, ${warnings.length} warnings.`);
process.exit(errors.length ? 1 : 0);
