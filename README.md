# SUPREME Lab website

Source for the website of the Security and Privacy Enhanced Machine Learning (SUPREME) Lab, Department of Computer Science, The University of Texas at El Paso.

It is a static site built with [Astro](https://astro.build). All content (people, papers, news, projects) lives in plain YAML and Markdown files under `src/content/`. Pages are generated from that content, so adding a paper once updates the publication list, the theme pages, the authors' profiles and the home page.

## Quick start

You need Node.js 22.23 or newer.

```bash
npm install
npm run fetch-legacy-images   # one time: copy photos from the old site (run on a machine that can reach cs.utep.edu)
npm run dev                   # http://localhost:4321, reloads as you edit
npm run build                 # checks content, builds to dist/, checks every internal link
npm run preview               # serves dist/ locally
npm test                      # unit tests for the publication sync
```

## Common tasks

| I want to | Do this | Guide |
| --- | --- | --- |
| Add a lab member | Copy `templates/person.yaml` to `src/content/people/first-last.yaml` | [MAINTENANCE](docs/MAINTENANCE.md#add-a-lab-member) |
| Move a graduate to alumni | Set `status: alumni`, `graduated`, `current_position` | [MAINTENANCE](docs/MAINTENANCE.md#a-student-graduates) |
| Add a paper | `npm run sync-publications`, approve in `data/sync/review.yaml`, `npm run review-publications` | [PUBLICATIONS](docs/PUBLICATIONS.md) |
| Add a paper by hand | Paste `templates/publication.yaml` into `src/content/publications.yaml` | [MAINTENANCE](docs/MAINTENANCE.md#add-a-paper-by-hand) |
| Post news | Add an item at the top of `src/content/news.yaml` | [MAINTENANCE](docs/MAINTENANCE.md#post-news) |
| Update openings | Edit `src/content/openings.yaml` | [MAINTENANCE](docs/MAINTENANCE.md#update-recruitment) |
| Change contact details | Edit `src/content/site.yaml` | [MAINTENANCE](docs/MAINTENANCE.md#site-wide-details) |

## Project structure

```
src/
  content/              all content; this is where you edit
    site.yaml           lab name, address, email, affiliations
    people/*.yaml       one file per person
    publications.yaml   every paper
    news.yaml           news, newest first
    themes/*.md         the six research domains
    projects/*.md       one file per project
    grants.yaml         funding
    openings.yaml       recruitment status
    resources.yaml      code, data, benchmarks
    gallery.yaml        lab photos
  content.config.ts     schemas that validate the content at build time
  pages/                one file per route
  components/           shared UI (header, publication entry, portraits, hero)
  lib/                  data helpers, BibTeX generator, URL helper
  styles/global.css     design tokens and shared styles
public/                 files copied as-is (images, favicon, social card)
scripts/                content validation, link check, publication sync, image fetch
templates/              annotated examples for new content
data/sync/              publication review queue and reports
docs/                   audit, research, design, maintenance, deployment, QA
.github/workflows/      deploy to GitHub Pages; weekly publication sync
```

## Deployment

Pushing to `main` builds and publishes the site to GitHub Pages through `.github/workflows/deploy.yml`. The same build also works under a nested path such as the UTEP CS web directory. See [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md).

## Documentation

- [docs/AUDIT.md](docs/AUDIT.md): audit of the old site, and the items that need a lab member to confirm
- [docs/RESEARCH.md](docs/RESEARCH.md): review of other lab and research websites
- [docs/DESIGN.md](docs/DESIGN.md): information architecture, design system and rationale
- [docs/MAINTENANCE.md](docs/MAINTENANCE.md): how to update content
- [docs/PUBLICATIONS.md](docs/PUBLICATIONS.md): the publication sync
- [docs/DEPLOYMENT.md](docs/DEPLOYMENT.md): hosting on GitHub Pages or UTEP
- [docs/QA.md](docs/QA.md): accessibility and performance results, and known gaps
