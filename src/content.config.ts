/**
 * Content schemas. Every file under src/content/ is validated against these
 * definitions at build time, so a typo (a wrong theme id, a missing year, a
 * malformed URL) stops the build with a message instead of shipping a broken page.
 *
 * See docs/MAINTENANCE.md for how to add people, papers, news and projects.
 */
import { defineCollection } from 'astro:content';
import { file, glob } from 'astro/loaders';
import { z } from 'astro/zod';

const url = z.string().url();
/** Six primary research pillars plus federated learning as a cross-cutting method. */
const themeId = z.enum(['agentic-ai', 'security-privacy', 'federated-learning', 'physical-distributed-ai', 'social-network-analysis', 'critical-infrastructure', 'applied-ml']);
/** Dates may be a year, a year-month, or a full date: "2026", "2026-05", "2026-05-14". */
const fuzzyDate = z
  .union([z.string(), z.number(), z.date()])
  .transform((v) => (v instanceof Date ? v.toISOString().slice(0, 10) : String(v)))
  .refine((v) => /^\d{4}(-\d{2}(-\d{2})?)?$/.test(v), 'Use YYYY, YYYY-MM or YYYY-MM-DD');

const people = defineCollection({
  loader: glob({ pattern: '*.yaml', base: './src/content/people' }),
  schema: z.object({
    name: z.string(),
    /** Other spellings used in author lists, e.g. "Sai Puppala". Used to link papers to profiles. */
    aliases: z.array(z.string()).default([]),
    role: z.enum(['pi', 'postdoc', 'phd', 'ms', 'undergrad', 'visiting']),
    status: z.enum(['current', 'alumni']),
    /** File name inside public/images/people/. Leave empty to show initials. */
    photo: z.string().optional(),
    title: z.string().optional(),
    department: z.string().optional(),
    institution: z.string().optional(),
    joined: fuzzyDate.optional(),
    graduated: fuzzyDate.optional(),
    degree_program: z.string().optional(),
    education: z.array(z.string()).default([]),
    previous_position: z.string().optional(),
    /** For alumni: where they went next. Only list verified placements. */
    current_position: z.string().optional(),
    current_position_url: url.optional(),
    interests: z.array(z.string()).default([]),
    themes: z.array(themeId).default([]),
    bio: z.string().optional(),
    recognition: z.array(z.object({ label: z.string(), url: url.optional() })).default([]),
    links: z
      .object({
        website: url.optional(),
        scholar: url.optional(),
        github: url.optional(),
        linkedin: url.optional(),
        orcid: url.optional(),
        dblp: url.optional(),
        twitter: url.optional(),
        researchgate: url.optional(),
      })
      .default({}),
    email: z.string().email().optional(),
    /** Lower numbers appear first within a group. */
    order: z.number().default(100),
    /** Set to false to keep a record without showing it. */
    visible: z.boolean().default(true),
  }),
});

const publications = defineCollection({
  loader: file('src/content/publications.yaml'),
  schema: z.object({
    title: z.string(),
    authors: z.array(z.string()).min(1),
    year: z.number().int().min(1990).max(2100),
    month: z.number().int().min(1).max(12).optional(),
    type: z.enum([
      'journal',
      'conference',
      'symposium',
      'workshop',
      'chapter',
      'book',
      'poster',
      'preprint',
      'report',
      'thesis',
    ]),
    /** Full venue name. */
    venue: z.string(),
    /** Short label shown in lists and used by the venue filter, e.g. "ICLR 2026". */
    venue_short: z.string().optional(),
    publisher: z.string().optional(),
    volume: z.string().optional(),
    issue: z.string().optional(),
    pages: z.string().optional(),
    status: z.enum(['published', 'accepted', 'under-review', 'preprint']).default('published'),
    doi: z.string().regex(/^10\.\d{4,9}\/\S+$/, 'DOI must look like 10.xxxx/...').optional(),
    arxiv: z.string().regex(/^\d{4}\.\d{4,5}(v\d+)?$/).optional(),
    url: url.optional(),
    pdf: url.optional(),
    code: url.optional(),
    data: url.optional(),
    project_page: url.optional(),
    slides: url.optional(),
    video: url.optional(),
    themes: z.array(themeId).default([]),
    featured: z.boolean().default(false),
    /**
     * Figure shown beside the paper on the Publications page. Either a file name inside
     * public/images/publications/ (SVG, PNG, JPG, GIF, WebP or MP4/WebM; animated SVGs work),
     * or a full URL. See docs/PUBLICATIONS.md, "Adding a figure".
     */
    figure: z.string().optional(),
    /** Describe what the figure shows, for screen readers. Required when `figure` is set. */
    figure_alt: z.string().optional(),
    award: z.string().optional(),
    /** Short factual note shown under the entry, e.g. "Acceptance rate 22%". */
    note: z.string().optional(),
    summary: z.string().optional(),
    /** Paste a hand-written BibTeX record here to override the generated one. */
    bibtex: z.string().optional(),
    /** Where this record came from (legacy-site, pi-site, dblp, openalex, crossref, manual). */
    source: z.array(z.string()).default([]),
    /** Field names the publication sync must never change, e.g. [title, venue]. */
    locked: z.array(z.string()).default([]),
    /** Hidden records stay in the data but are not published. */
    hidden: z.boolean().default(false),
  }),
});

const news = defineCollection({
  loader: file('src/content/news.yaml'),
  schema: z.object({
    date: fuzzyDate,
    title: z.string(),
    category: z.enum([
      'publication',
      'award',
      'grant',
      'people',
      'talk',
      'media',
      'service',
      'event',
      'announcement',
    ]),
    body: z.string().optional(),
    /** Optional editorial image used for image-led news cards. */
    image: z.string().optional(),
    link: url.optional(),
    link_label: z.string().optional(),
    /** Publication ids this item is about. */
    publications: z.array(z.string()).default([]),
    people: z.array(z.string()).default([]),
    featured: z.boolean().default(false),
    /** Internal note for editors, e.g. why a date is approximate. Not shown. */
    editor_note: z.string().optional(),
  }),
});

const themes = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/themes' }),
  schema: z.object({
    title: z.string(),
    short: z.string(),
    question: z.string(),
    order: z.number(),
    /** Accent color for the domain. */
    color: z.enum(['violet', 'blue', 'fuchsia', 'coral', 'amber', 'green']),
    /** Icon drawn for the domain (see src/components/DomainIcon.astro). */
    icon: z.enum(['agent', 'shield', 'federated', 'network', 'reactor', 'spark']),
    /** Research interests within the domain, shown as a list on the home and domain pages. */
    interests: z.array(z.string()).default([]),
    applications: z.array(z.string()).default([]),
  }),
});

const projects = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/projects' }),
  schema: z.object({
    title: z.string(),
    summary: z.string(),
    /** Only set when verified, e.g. from a grant's dates. Leave out if unknown. */
    status: z.enum(['active', 'completed']).optional(),
    start: fuzzyDate.optional(),
    end: fuzzyDate.optional(),
    themes: z.array(themeId).default([]),
    people: z.array(z.string()).default([]),
    publications: z.array(z.string()).default([]),
    grants: z.array(z.string()).default([]),
    links: z
      .array(z.object({ label: z.string(), url }))
      .default([]),
    order: z.number().default(100),
    featured: z.boolean().default(false),
  }),
});

const grants = defineCollection({
  loader: file('src/content/grants.yaml'),
  schema: z.object({
    sponsor: z.string(),
    sponsor_short: z.string(),
    program: z.string().optional(),
    title: z.string(),
    role: z.string(),
    amount: z.number().optional(),
    start: fuzzyDate,
    end: fuzzyDate.optional(),
    award_url: url.optional(),
    note: z.string().optional(),
  }),
});

const openings = defineCollection({
  loader: file('src/content/openings.yaml'),
  schema: z.object({
    title: z.string(),
    level: z.enum(['phd', 'ms', 'undergrad', 'postdoc', 'visiting']),
    /** confirmed: a real, funded opening the PI has announced. interest: we welcome enquiries. closed: not taking applicants. */
    status: z.enum(['confirmed', 'interest', 'closed']),
    funding: z.string().optional(),
    description: z.string(),
    source: z.string().optional(),
    updated: fuzzyDate,
  }),
});

const resources = defineCollection({
  loader: file('src/content/resources.yaml'),
  schema: z.object({
    title: z.string(),
    kind: z.enum(['code', 'dataset', 'benchmark', 'project-page', 'demo', 'tutorial', 'talk']),
    description: z.string(),
    url,
    publication: z.string().optional(),
    themes: z.array(themeId).default([]),
  }),
});

const gallery = defineCollection({
  loader: file('src/content/gallery.yaml'),
  schema: z.object({
    file: z.string(),
    alt: z.string(),
    caption: z.string().optional(),
    date: fuzzyDate.optional(),
  }),
});

export const collections = { people, publications, news, themes, projects, grants, openings, resources, gallery };
