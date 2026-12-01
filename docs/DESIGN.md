# Design and information architecture

## Audiences and the journeys the site is built around

| Visitor | What they need | Path |
| --- | --- | --- |
| Prospective Ph.D. student | Is the lab recruiting, is it funded, what would I work on, how do I apply | Home ("Open now" line) to Join, then Research themes and recent papers |
| Researcher or reviewer | What the lab publishes and where; citations | Publications with filters and BibTeX; profiles |
| Collaborator, industry, funder | Research themes, current funded projects, who to contact | Research to Projects to Contact |
| UTEP undergraduate | Can I join, who are the students | Join (undergraduate opening), People |
| Media, conference organiser | Who the director is, recent news, contact | People (director), News, Contact |

Within five seconds of opening the home page a visitor sees: the lab's name and what it studies (hero figure and headline), that it is at UTEP in the Department of Computer Science and who directs it (paragraph beside the headline), why it matters (the headline itself), and how to engage (two buttons and the "Open now" line).

## Sitemap

```
/                          Home
/research/                 Research overview, theme index, theme-by-year chart, funding, affiliations
/research/<theme>/         5 theme pages: overview, applications, projects, people, publications
/projects/                 Funded projects, then research lines
/projects/<id>/            14 project pages: problem, approach, funding, team, related papers
/publications/             Searchable, filterable library with BibTeX
/people/                   Director, students by role, alumni table, lab photos
/people/<id>/              29 profiles with papers, projects and news attached automatically
/news/                     Highlights, filterable archive by year
/join/                     Openings, reasons, topics, how to apply, questions
/resources/                Code, benchmarks and project pages
/contact/                  Email, address, department, who to write to
/accessibility/            Accessibility statement
/404.html, /robots.txt, /sitemap-index.xml
```

Changes from the proposed structure: Projects and Resources were kept but moved down in priority. Resources is in the footer ("Code and data") because the lab has three released artifacts today; it grows automatically as `code` and `data` links are added to papers. The old Gallery page became a section of People. Contact sits in the main navigation because it is a common reason to visit. No dropdown menus: seven items fit on one line on desktop.

> **2026 redesign (current).** The site moved to a more colorful system. Palette comes from the SUPREME Lab logo (sky blue `#0b8fe0`, red, lock yellow, green) plus one accent per research domain: violet `#7c3aed` Agentic AI, blue `#0284c7` Security and Privacy, coral `#e11d48` Social Network Analysis, green `#059669` Applications of ML (each with a `-text` variant that passes 4.5:1 on white and a `-soft` tint). An "aurora" gradient (violet, sky, green, amber) marks headings, rules and the header edge. The home hero is the lab video (muted, pausable, no autoplay with reduced motion); the differential-privacy point cloud is now an interactive section further down. Papers can carry figures (animated SVGs for 2026) that alternate sides. Cards use a 14px radius and soft shadows. Tokens live at the top of `src/styles/global.css`; the notes below describe the original version and are kept for its rationale.

## Creative direction

Three directions were considered:

1. **Adversarial boundary.** A two-class point cloud with a decision boundary; the cursor perturbs points across it. Tied to adversarial ML, but needs a pointer (weak on touch and keyboard) and looks like a textbook figure.
2. **Federated network.** Nodes exchanging model updates. Rejected: animated network graphs are the most common "AI" visual and say nothing specific.
3. **Privacy budget (chosen).** The lab's name drawn as points, each moved by Laplace noise of scale 1/ε. A slider sets ε. Low ε hides the name, high ε reveals it. This is literally the mechanism behind differential privacy, it works by keyboard and touch through a standard range input, and it makes the lab's name the subject of its own research. Orange marks the points noise moved furthest. One 2.2-second animation from noisy to legible plays on load and is skipped for reduced motion.

Everything else is quiet so the figure carries the identity. The figure is captioned "Figure 1." like a paper, which sets the tone for the rest of the site.

## Design system

### Color

| Token | Value | Use |
| --- | --- | --- |
| `--ink` | `#041E42` (UTEP blue) | Text, dark bands, rules that mark structure |
| `--paper` | `#FBFBF9` | Page background |
| `--slate` | `#45566E` | Secondary text (7.2:1 on paper) |
| `--mist` | `#ECEFF3` | Filter panels, news band, placeholders |
| `--rule` | `#C9D1DB` | Hairlines between list items |
| `--orange` | `#FF8200` (UTEP orange) | Link underlines, focus on dark, buttons, slider, chart accents. Never body text on paper (2.4:1) |
| `--orange-text` | `#A85300` | Orange text and focus rings on paper (5.2:1) |
| `--night-text` | `#A9B8CC` | Secondary text on ink (8.2:1) |

Both brand colors come from UTEP's palette. There are no gradients, glows or glass effects.

### Type

- **Newsreader** (variable, optical sizes) for headings, paper titles and the hero. An editorial serif that reads as scholarly without the usual Playfair or Garamond look.
- **Atkinson Hyperlegible Next** (variable) for text and interface. Designed by the Braille Institute for low-vision readers; its distinct letterforms (including the slashed zero) suit a site that lists DOIs, page ranges and model names.
- System monospace only inside BibTeX blocks.
- Both fonts are self-hosted with Fontsource and preloaded; no requests go to Google Fonts.
- Scale (rem): 0.9, 1.0625/1.125 (body), 1.3, 1.5 to 1.85, 1.9 to 2.6, 2.4 to 3.6, 2.6 to 4.75 (fluid with `clamp`). Body line height 1.6, measure about 68 characters.
- No all-caps labels, no tracked-out eyebrows, no "01 / 02" numbering except the three application steps, which are a real sequence.

### Layout

- **Marginal headings.** Every section puts its heading and a one-line note in a narrow left column (3 of 12) with content on the right (9 of 12), like margin notes in a paper. On wide screens the heading stays in view while the section scrolls (useful in the long publication list). Below 56 rem it collapses to one column.
- Lists of things are separated by hairline rules, not boxed in cards. Rules mark items; the thicker 3 px ink rule marks a primary item (funded projects, project facts, contact blocks).
- Maximum content width 82 rem; gutters 1.25 to 3 rem.
- Radius 3 px everywhere it appears (buttons, inputs, images).

### Components

`Header`, `Footer`, `Mark` (logo), `Hero`, `Portrait` (photo or initials), `Authors` (links lab members), `PubEntry` (one paper with links and BibTeX), `PubList` (papers by year), `ThemeMatrix` (build-time SVG chart), `CopyScript`.

### Interaction and motion

- One page-load animation (the hero), skipped when reduced motion is requested.
- Cross-page fades use the browser's native view transitions (no JavaScript); disabled for reduced motion.
- Hover and focus: link underlines thicken; focus rings are 3 px and always visible.
- Filters respond as you type, report results in a live region, and write the state to the URL so filtered views can be shared.
- No carousels, parallax, scroll hijacking, custom cursors or loading screens.

### Data visualization

The Research page's theme-by-year chart is a dot matrix rendered as SVG at build time: dot area proportional to the count, numbers printed inside larger dots, a text description of every value for screen readers, and no color encoding.

## Technology choice

| Option | Verdict |
| --- | --- |
| **Astro 7 (chosen)** | Generates static HTML with no client framework; ships only the few small scripts the site needs (hero, filters, menu). Typed content collections validate every YAML file at build time. Built-in base-path support for nested hosting. Official GitHub Pages workflow. |
| Jekyll | Native to GitHub Pages without a workflow, but GitHub's plugin restrictions, Ruby setup on lab machines, and no schema validation of data files. |
| Next.js | Static export works, but it ships a React runtime for a content site and adds complexity with no benefit here. |
| Hugo / Eleventy | Both capable. Astro was preferred for schema validation and component ergonomics. |
| Tailwind CSS | Not used. One small hand-written stylesheet with design tokens is easier for future maintainers to read than utility classes, and adds no dependency. |

Runtime dependencies: `astro`, `@astrojs/sitemap`, two Fontsource font packages, and `yaml`.
