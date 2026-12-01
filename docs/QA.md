# Quality checks

All results below were measured on 30 November 2026 against a local production build (`npm run build && npm run preview`) in headless Chrome 153. **People and gallery photos were not present** (they could not be downloaded in the build environment), so the people pages showed initials. Re-run the checks after adding photos.

## Automated checks run on every build

| Check | Command | Result |
| --- | --- | --- |
| Content validation (references, duplicate DOIs and ids, YAML syntax) | `npm run validate` | 0 errors; 4 warnings (missing photos, two Ph.D. students with no papers yet) |
| Schema validation of every content file | part of `astro build` | passes |
| Internal links and #anchors in all 59 pages | `npm run check-links` | 2,799 links, 0 broken |
| Same, built under `/website` (GitHub project site) and `/stalukder/supremelab` (UTEP) | | 2,799 links each, 0 broken |
| Publication sync unit tests | `npm test` | 11 of 11 pass |

## Accessibility

axe-core 4 (WCAG 2.0, 2.1 and 2.2 A and AA rules plus best practices), with reduced motion on, at 1280 px and 390 px wide, on 17 pages covering every template (home, publications, people, two profiles, research, three theme pages, projects, two project pages, news, join, resources, contact, accessibility, 404): **0 violations** after fixes. Issues found and fixed along the way: the logo link's accessible name did not contain its visible text; two scroll regions shared a label with their section; links inside the SVG chart made it a nested interactive element; some list links were under 24 px tall.

Scripted keyboard and no-JavaScript checks in headless Chrome:

- Keyboard: the first Tab reaches the skip link, which moves focus to the main content; the ε slider responds to arrow keys; Escape closes the mobile menu and returns focus to its button; BibTeX disclosures open with Enter. Focus rings were visible on every element checked.
- Reduced motion: the hero shows its final state with no animation; page transitions are off.
- Without JavaScript: all 97 publications render, the navigation is shown open with the menu button hidden, and the hero shows a static wordmark. Search and filters need JavaScript.
- Contrast: every text color pair is at least 4.5:1 (body text 16:1, secondary text 7.2:1, orange text 5.2:1, secondary text on navy 8.2:1).

Not tested: real screen readers (NVDA, JAWS, VoiceOver). An axe pass is not a full accessibility audit; a short session with VoiceOver or NVDA on the Publications and Join pages is recommended before launch.

## Lighthouse

Lighthouse 13, mobile preset (simulated slow 4G and CPU throttling), localhost:

| Page | Performance | Accessibility | Best practices | SEO | LCP | CLS |
| --- | --- | --- | --- | --- | --- | --- |
| Home | 100 | 100 | 100 | 100 | 0.9 s | 0 |
| Publications | 100 | 100 | 100 | 100 | 0.9 s | 0.025 |
| People | 100 | 100 | 100 | 100 | 0.8 s | 0 |
| Director profile | 100 | 100 | 100 | 100 | 0.9 s | 0 |
| Research | 100 | 100 | 100 | 100 | 0.8 s | 0 |
| Join | 100 | 100 | 100 | 100 | 0.8 s | 0 |

Before preloading the two fonts, the home and people pages had layout shift of 0.14 and 0.40 (scores 95 and 81); preloading fixed it. Expect slightly lower numbers on the live site (network latency, and photos once added). Keep portraits under 200 KB.

Page weight: home 47 KB HTML (10 KB compressed), publications 347 KB HTML (36 KB compressed, all 97 papers server-rendered for search engines), 18 KB of CSS, no external scripts, two preloaded fonts (about 60 KB).

## Functional tests

Scripted in headless Chrome:

- Publications: search "federated" gives 18 of 97; adding year 2024 gives 7; adding author Saika Zaman gives 1; "Clear filters" restores 97; turning off preprints gives 82; `?theme=critical-infrastructure&selected=1` restores the filter from the URL (2 results); BibTeX opens and contains a valid record.
- News: the Grant filter shows 4 of 44.
- Mobile menu: hidden at 390 px, opens on tap, `aria-expanded` updates.

## Publication sync

- Unit tests cover DOI and arXiv parsing, DBLP XML, OpenAlex mapping, strong and name-only author matching (including a same-name author who is not the PI), duplicate detection by DOI, arXiv id and title, preprint-to-published upgrades, merging across sources, BibTeX import, and id generation.
- An end-to-end run against fixtures, followed by approval and `review-publications`, changed only the approved records and kept the file's comments and formatting.
- **Not tested against the live APIs.** The build environment could not reach DBLP, OpenAlex or Crossref. The OpenAlex field names were checked against a live API response and the DBLP format against the person page, but the first real run should be watched: `npm run sync-publications -- --dry-run`.

## Responsive layouts

Checked by screenshot at 1440, 1280 and 390 px wide (home, publications, people, profile, research, theme, projects, project, join, news). Layouts switch to one column below 56 rem (896 px); the filters fold into two columns on phones.

## Known gaps

- Photos are not in the repository yet (run `npm run fetch-legacy-images`).
- The site lists 97 of the 130+ publications Dr. Talukder reports; the first sync should close most of the gap.
- Items listed in [AUDIT.md](AUDIT.md) need confirmation by the lab.
- Tablet width was checked by screenshot at 820 px for the home and people pages only.
