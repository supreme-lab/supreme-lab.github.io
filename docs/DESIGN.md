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

> **Current visual direction.** SUPREME Lab uses a restrained academic/editorial system aligned with UTEP's institutional identity. The page background is warm off-white; primary text and dark sections use UTEP Blue; UTEP Orange is reserved for rules, small markers, active states and calls to action. Orange text uses a darker accessible variant rather than the bright brand orange. Research-domain labels remain neutral so the subject matter, not a rainbow of category colors, carries the emphasis. The home hero retains the lab video as a full-bleed background, with a restrained navy scrim and white text. Layout favors whitespace, fine rules and simple rectangular controls over gradients, glows, glass effects and decorative cards. The differential-privacy point-cloud figure remains an interactive section further down the page.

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
| `--ink` | `#041E42` (UTEP Blue) | Primary text, navigation and dark sections |
| `--paper` | `#FBFAF7` | Warm off-white page background |
| `--slate` | `#526174` | Secondary text |
| `--mist` | `#F0F1F2` | Quiet section bands and placeholders |
| `--rule` | `#D6DBE1` | Hairlines between list items |
| `--orange` | `#FF8200` (UTEP Orange) | Decorative accents, rules, button fills and chart markers; not small text on white |
| `--orange-text` | `#A85300` | Orange text and focus rings on light backgrounds |
| `--night-text` | `#D5DCE5` | Secondary text on UTEP Blue |

Both brand colors come from UTEP's palette. There are no gradients, glows or glass effects.

### Type

- **Inter / system sans-serif stack** for headings, body copy and interface. The consistent contemporary sans-serif gives the site a clear, cohesive research-institute character.
- System monospace only inside BibTeX blocks.
- No remote font requests; the system stack uses locally available fonts.
- Scale (rem): 0.9, 1.0625/1.125 (body), 1.3, 1.5 to 1.85, 1.9 to 2.6, 2.4 to 3.6, 2.6 to 4.75 (fluid with `clamp`). Body line height 1.6, measure about 68 characters.
- Eyebrows use restrained uppercase labels with modest tracking; avoid decorative numbering and oversized display treatments.

### Layout

- **Marginal headings.** Every section puts its heading and a one-line note in a narrow left column (3 of 12) with content on the right (9 of 12), like margin notes in a paper. On wide screens the heading stays in view while the section scrolls (useful in the long publication list). Below 56 rem it collapses to one column.
- Lists of things are separated by hairline rules, not boxed in cards. Rules mark items; a short orange rule identifies section headings and key markers.
- Maximum content width 82 rem; gutters 1.25 to 3 rem.
- Small 3–4 px radii on controls and image corners; avoid pill-shaped UI.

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
