# Review of research lab websites

## Scope

Home pages visited and screenshotted on 29 November 2026: MIT CSAIL, Berkeley AI Research (BAIR), Stanford AI Lab (SAIL), ETH Zürich SPY Lab (Secure and Private AI, the closest match to SUPREME in subject), Carnegie Mellon CyLab, Google DeepMind (research page; a media overlay covered most of the first screen), and Microsoft Research.

Not visited for this review: Harvard, Princeton, Oxford and Awwwards showcases. Points below are drawn from the sites actually visited.

## What each does well, and where it falls short

| Site | Strong | Weak |
| --- | --- | --- |
| **MIT CSAIL** | Research areas double as an index, each showing counts of people, projects and groups. Recent stories sit inside each area, so the area page is always current. | The hero is a full-bleed building photo with a carousel; the first screen says little about the research itself. Dark header blocks much of the photo. |
| **BAIR** | A recognisable mark (the circuit bear) that is clearly theirs. Blog is central, which keeps the site alive. | Auto-rotating hero carousel with generic copy ("Creating Knowledge"); text set on highlighted boxes is hard to read. |
| **Stanford AI Lab** | People-first: the hero is photos of researchers at work. Navigation names real audiences (faculty, postdocs, courses, outreach). | Hexagon photo masks and large pale shapes look decorative rather than meaningful. |
| **ETH SPY Lab** | One paragraph says exactly what the lab does and how ("by designing attacks that probe the worst-case performance"). Group photo, then a dated news list. Fast, plain, usable. | Visually generic; the site looks like many others and does not express the work. |
| **CMU CyLab** | Strong editorial typography; news cards with large dates; one-sentence mission at the top. | Orange slab and diagonal pattern compete with content; dense on mobile. |
| **Google DeepMind** | Product-grade imagery and typography; every piece of research has a visual. | Depends on a media budget and a design team no university lab has; heavy pages. |
| **Microsoft Research** | Story-led hero tied to a specific result, then "our research lens" that explains the organisation. | Corporate template; many cards of equal weight. |

## Patterns worth adopting

1. **Say what you do in one sentence, near the top** (SPY Lab, CyLab). The new home page leads with a plain mission statement and a two-sentence description naming the director, department and university.
2. **Make research areas an index with live numbers** (CSAIL). The theme list on the home and Research pages shows publication and author counts computed from the data, so they never go stale or get inflated.
3. **People as the center of a lab site** (SAIL). Every member has a profile with their papers attached automatically; alumni placements are shown on the People page and used on the recruitment page.
4. **Keep the site current with a simple news stream** (SPY Lab, BAIR). News lives in one file; the six newest items appear on the home page.
5. **One distinctive visual idea that belongs to the lab** (BAIR's bear, DeepMind's research imagery). For SUPREME the idea is the privacy-noise point cloud: the lab's name released through the Laplace mechanism, with ε under the visitor's control. It explains differential privacy in five seconds and cannot be mistaken for any other lab.

## Patterns avoided

- Hero carousels and auto-rotating content (CSAIL, BAIR): they hide information and fail accessibility guidance on moving content.
- Decorative shapes and photo masks with no meaning (SAIL hexagons).
- Card grids where everything has equal weight (Microsoft Research): the new site uses ruled lists and a marginal heading column so hierarchy comes from typography.
- Stock imagery of padlocks, shields and glowing networks, which none of the leading sites use either.

## Where the new site aims to do better than all of them

- **Publications**: the publication pages of these sites were not reviewed in depth. The new Publications page combines search, filters by year, theme, lab author, venue and type, shareable filtered URLs, and BibTeX for every entry, which most lab sites offer only in part.
- **Honest recruitment**: openings are labelled "Open now" only when the PI has announced a funded position; everything else is "Enquiries welcome".
- **Maintenance**: content in YAML with schema validation and a link checker, so a graduate student can update it without touching code, and mistakes stop the build instead of reaching the live site.
- **Privacy**: no cookies, analytics or third-party requests, which suits a privacy lab and avoids a consent banner.
