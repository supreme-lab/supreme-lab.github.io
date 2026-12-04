# Audit of the existing site and content migration

Initial audit 29 November 2026; follow-up content pass 3 December 2026. Sources read:

- Legacy lab site: `https://www.cs.utep.edu/stalukder/supremelab/` (index, people, projects, news, publications, gallery, contact, and the two header links)
- Dr. Talukder's homepage: `https://www.cs.utep.edu/stalukder/` (home, research, publications, awards)
- DBLP record for Dr. Talukder, pid 203/0239 (80 entries)

## What was wrong with the old site

### Broken or non-working

- The header links "Contact Us" (`about-medrc/contact.html`) and "News & Events" (`news-events.html`) return a WordPress "Page not found" page.
- The contact form submits to `index.html` with GET. Messages go nowhere, and anything typed ends up in the URL.
- The search box has no working search behind it.
- 25 of 29 "See Profile" links point to `#`.
- Every "Read More" in the news list and "View More News..." point to `#`.
- The footer "Accessibility" link points to `#`.

### Out of date

- The newest news item is from October 2023. Dr. Talukder's homepage lists more than 30 later items (NRC grant, ICLR, PoPETs, npj AI, NeurIPS workshop, AAAI symposium, a Ph.D. graduation).
- The publication list stops at early 2024 and still shows five papers as "under review", one of which was later published (ICWSM 2024).
- Six projects are labelled "ongoing" but all date from 2022 to 2023. The lab's current funded work (NRC, NSF CRII, IBM–IIDAI) is not mentioned.
- The home page names the 2022 NSF CRII award as the research highlight.

### Inconsistent

- The People page footer shows the SIU Carbondale address and phone; other pages show UTEP.
- The navigation's accessible names do not match its visible labels (screen readers hear "Academic Programs", "Admissions" and "Seminars" for News, Publications and Gallery). These are left over from a template.
- The hiring notice shows `stalukder AT cs.utep.edu` but links to `stalukder@utep.edu`.
- All undergraduates share one identical list of research interests, and so do most M.S. alumni. This looks like copied placeholder text.
- Sai Puppala is listed under Ph.D. students although he has graduated.
- Project descriptions are written in a casual tone ("a cool new tool", "a digital bouncer", "super efficient!") that does not match the publications.

### Usability and accessibility

- People photos are CSS backgrounds with no alternative text. Gallery images have `alt="img"`.
- Headings are styled banners rather than a document outline; there is no skip link.
- Publications are one long unsearchable list with no links, DOIs or BibTeX.
- No page-specific titles, descriptions, social cards, sitemap or structured data.

## What was migrated, and how

| Content | Records | Where now | Notes |
| --- | --- | --- | --- |
| People | 29 (PI, 5 current Ph.D., 1 Ph.D. alumnus, 8 M.S. alumni, 6 current undergraduates, 8 undergraduate alumni) | `src/content/people/` | Education, previous positions, placements and personal sites kept as given. Photos referenced by their original file names. |
| Publications | 112 records, 108 shown | `src/content/publications.yaml` | Legacy list merged with Dr. Talukder's selected publications and DBLP. Authors, venues and pages taken from DBLP where it had them. DOIs only where a source gave them. |
| News | 45 items | `src/content/news.yaml` | Legacy items keep their dates. Items from the PI homepage had no dates; see below. |
| Projects | 14 | `src/content/projects/` | The six legacy projects rewritten in a neutral academic tone with every number kept; plus funded projects from the awards page and two research lines built from recent papers. |
| Research themes | 7 (six primary pillars plus federated learning as a cross-cutting method) | `src/content/themes/` | Derived from the lab's own research statement and the PI's research summary. |
| Grants | 5 | `src/content/grants.yaml` | From the PI awards page, with sponsors, roles, amounts and dates as stated. |
| Gallery | 6 photos | `src/content/gallery.yaml` | Captions and alt text written from thumbnails; please check them. The 15 classroom photos on the old gallery page were not migrated because they show identifiable students whose consent is unknown. |

Nothing in the new site was invented: no metrics, citation counts, collaborators, funders or placements beyond those stated by the sources above. Counts shown on the site (papers per theme, students, alumni) are computed from the content files at build time.

## Items that need a lab member to confirm

These are flagged in the content files with `editor_note` (news) or kept hidden (`hidden: true`).

### Conflicts between sources

1. **UTEP Pioneering Researcher**: the current PI bio and UTEP faculty profile say 2026; the faculty profile records 28 January 2026, while the awards page and an announcement list say 2025. The site uses 28 January 2026, following the faculty profile, pending reconciliation.
2. **NSF CRII award**: SIU News (March 2022) gives about $158,000; the awards page gives $157,888 with dates October 2024 to March 2027. The site shows $157,888 and notes that the award began at SIU in 2022. Please confirm the dates.
3. **ICWSM 2018 acceptance rate**: the legacy list says 16%, the PI publication page says 19%. The site shows neither.
4. **Best Paper Award**: the awards page lists "Best Paper Award, ICEEICT (2014)", but the publication list marks the 2017 ICCTCEEC paper as best paper and has no award on the 2014 ICEEICT paper. The site shows the award on the 2017 paper only, as in the publication list.
5. **Lab room vs office**: the lab site gives CCSB 2.0902; the PI homepage gives his office as CCSB 3.0502. The site lists both.
6. **Blockchain book title**: legacy news says "Blockchain and Smart-Contract Technologies for Innovative Applications"; the publication list says "Building Cybersecurity Applications with Blockchain and Smart Contracts". The site uses the latter and merged the two news items.
7. **PoPETs year**: news says "PoPETs/PETS 2025"; the paper is in the 2026 volume. The site shows it as PoPETs 2026, accepted in 2025.
8. **NeurIPS 2026 paper**: venue wording is standardized to "NeurIPS 2026" per lab preference; the underlying record remains marked as accepted.

### Dates that were inferred

The PI homepage news has no dates. Each item's year was taken from its content (for example "ASONAM 2025"). Three items had no year in their text and were placed by their position in the list: the NSF SaTC review panel (2026), and the M.S. thesis defenses of Alaa Alotaibi and Saika Zaman (2024). The year Dr. Talukder joined IDEAS is also inferred (2022).

### People

- **Sai Puppala** is now listed as a Ph.D. alumnus (graduated May 2026, Assistant Professor at New Mexico Tech). His Ph.D. is recorded at SIU Carbondale, as on the old site.
- **Research interests** of the six current undergraduates and of most M.S. alumni are identical copies. They are kept, but each person should update their own.
- **Placements** are missing for all eight M.S. alumni. Only add them once confirmed.
- **Jannatul Ferdaus** is a co-author on 2024 and 2026 papers but is not on the old People page. Add a profile if she is a lab member.
- **James Newson** and **Braulio Banuelos** have no papers in the list yet; if they publish under another spelling, add it to `aliases`.
- **Photos** are stored in `public/images/people/` and `public/images/gallery/`; verify each referenced filename exists in the deployment branch.
- **Email addresses** are shown only for the PI. Add others only with each person's agreement.

### Publications

- **Hidden as stale "under review"** (2023 to 2024): FriendLock (IEEE TCSS), the personality-prediction LDP paper (ACM TOPS), the contractual agriculture paper (BDAB 2024), and the Bangla identity paper submitted to ICWSM 2024 (possibly published as SocialGuard at COMPSAC 2024). Unhide with the final venue, or delete.
- **External links**: 41 records still have no verified direct paper, DOI or preprint URL. They remain listed with generated BibTeX rather than receiving guessed links; add verified links as source records are checked.
- **Missing papers**: all eight ASONAM 2024 papers, all five ASONAM 2025 papers and all five ANS 2024 conference papers are now indexed from their official programs/proceedings. The six NPIC&HMIT 2025 papers are only partially indexed (three verified records). Dr. Talukder reports 140+ publications; 108 are currently indexed in the catalogue. Further publication sync and lab review are needed to expand the curated catalogue.
- **Not migrated**: the 2024 ASONAM workshop version of "A Visual Approach to Tracking Emotional Sentiment Dynamics" (a one-page entry on DBLP that duplicates the ICWSM paper).
- **Theme tags** were assigned during migration. Please review them; they control the theme pages and the chart on the Research page.

### Recruitment page

The FAQ and application steps contain only what the PI homepage states, plus general guidance ("We suggest including your CV, transcripts..."). Please confirm the suggested email contents and the description of how admission and advising work together.

### Hosting

- `source_repo` in `site.yaml` assumes the repository will be `supreme-lab/supreme-lab.github.io`.
- The UTEP pages for AAII, IDEAS and CAHSI are linked as they were on the old site; their addresses were not re-checked.
