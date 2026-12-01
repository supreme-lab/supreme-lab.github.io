# Updating the site

Everything you edit is in `src/content/`. You never need to touch the page or component code to change content. After an edit:

```bash
npm run dev        # see the change at http://localhost:4321
npm run build      # before you push: validates content and checks links
```

If something is wrong, the build stops with a message naming the file and the field. Common messages are explained at the end of this guide.

Dates can be `2026`, `2026-05` or `2026-05-14`. Use the most precise date you can verify.

## Add a lab member

1. Copy `templates/person.yaml` to `src/content/people/first-last.yaml`. The file name becomes the URL (`/people/first-last/`) and the person's id elsewhere.
2. Fill in at least `name`, `role` (`pi`, `postdoc`, `phd`, `ms`, `undergrad`, `visiting`) and `status` (`current` or `alumni`).
3. Add the photo (below) and set `photo: first-last.jpg`.
4. If the person appears in author lists under another spelling (for example "Sai Puppala" for "Sai Mani Teja Puppala"), add it to `aliases`. Their papers then link to their profile automatically.

The person appears on the People page, the home page (if current), the relevant theme pages, and in the "Lab author" filter on the Publications page.

## Photos

- Portraits go in `public/images/people/`. Use a 4:5 portrait about 800 px tall, JPEG or WebP, under 200 KB.
- Lab photos go in `public/images/gallery/` with an entry in `src/content/gallery.yaml`. Write `alt` text that says what is in the picture.
- If a photo file is missing, the site shows the person's initials instead and the build prints a warning.
- To shrink a photo on macOS: `sips -Z 800 photo.jpg`. On Linux: `convert photo.jpg -resize x800 -quality 82 photo.jpg`.

## A student graduates

In their file:

```yaml
status: alumni
graduated: 2028-05
current_position: Assistant Professor, Example University   # only once confirmed
```

They move from the current members to the Alumni table. Their profile and papers stay. Consider a news item too.

## Add a paper by hand

The usual route is the sync (see [PUBLICATIONS.md](PUBLICATIONS.md)). To add one by hand, paste the block from `templates/publication.yaml` into `src/content/publications.yaml`:

- `id` must be unique. Use first author's family name, year and first title word: `hossain2027guardrails`.
- `authors` exactly as printed on the paper. Lab members are recognised from their `name` and `aliases`.
- `themes` decides which research pages list the paper. Use one or more of `ai-security`, `privacy-fl`, `online-safety`, `critical-infrastructure`, `ai-for-good`.
- `featured: true` puts the paper in "Recent work" on the home page (the four newest featured papers are shown).
- Quote any title that contains a colon.

The BibTeX record is generated automatically. If you need a specific record, paste it into `bibtex:`.

To stop the sync from changing fields you corrected by hand, list them: `locked: [title, venue]`.

## Post news

Add an item at the top of `src/content/news.yaml` (copy `templates/news.yaml`). Items are grouped by year; within a year they keep the file's order, so put the newest first.

- `publications: [paper-id]` links the item to papers and shows it on the authors' profiles.
- `people: [person-id]` shows it on those profiles.
- `featured: true` pins it under Highlights on the News page. Keep two or three featured items at most.

The six newest items appear on the home page automatically.

## Add a project

Copy `templates/project.md` to `src/content/projects/short-name.md`. Set `status` only when you know it (for funded projects, from the award dates). The team is built from the director, anyone in `people`, and the lab authors of the papers in `publications`. `featured: true` shows the project on the home page (first four by `order`).

## Update recruitment

Edit `src/content/openings.yaml`.

- `status: confirmed` is shown as "Open now". Use it only for real, announced positions.
- `status: interest` is shown as "Enquiries welcome".
- `status: closed` is shown as "Not recruiting".
- Change `updated` whenever you edit, so visitors know the information is current.

The home page's "Open now" line uses the first confirmed opening.

## Funding

Add awards to `src/content/grants.yaml`. The home page lists awards whose end date has not passed; the Research page lists all of them. Link a grant to a project with the project's `grants: [id]`.

## Research domains

The six domains (Agentic AI, Security and Privacy, Federated Learning, Social Network Analysis, Cyber-Physical and Nuclear Security, Applications of Machine Learning) live in `src/content/themes/`, one Markdown file each, with ids `agentic-ai`, `security-privacy`, `federated-learning`, `social-network-analysis`, `critical-infrastructure` and `applied-ml`. Each file sets a `color` (violet, blue, fuchsia, coral, amber, green), an `icon` (agent, shield, federated, network, reactor, spark) and a list of research `interests` shown on the home page and the domain page. Papers, people and projects point at domains through their `themes:` list. To add another domain, add a Markdown file and add its id to the `themeId` list at the top of `src/content.config.ts`.

## Publication figures

Any paper can have a figure, shown beside it on the Publications page, the home page, domain pages and people pages. Papers with figures alternate left and right automatically.

1. Put the file in `public/images/publications/`. Animated SVG, PNG, JPG, GIF, WebP, MP4 and WebM all work; keep it about 8:5 (for example 960 x 600).
2. In `src/content/publications.yaml`, add to the paper:
   ```yaml
   figure: myid2025.svg
   figure_alt: "What the figure shows, in one or two sentences."
   ```
3. Run `npm run validate`. It reports a missing file or missing `figure_alt`.

Every paper currently has an animated SVG figure:

- 2026 papers: hand-built in `scripts/figures/make-2026-figures.py`.
- Earlier papers: generated by `scripts/figures/make-figures.py` from the motif library in `scripts/figures/motifs.py` (federated clients and server, friend networks, emotion streams, Bangla text classification, nuclear plants, blockchains, medical scans, handwriting with privacy noise, mobile IP and more). Each paper has one line in `SPECS` that picks a motif and sets its label, colors, numbers and layout. Change a line and run `python scripts/figures/make-figures.py --svg-only` to redraw.
- A new paper: add a line to `SPECS` and run `python scripts/figures/make-figures.py` (it also writes `figure` and `figure_alt` into the YAML for papers that do not have them yet), or drop in your own image as described above.

Each figure is self-contained and stops animating for visitors who prefer reduced motion.

## Landing-page video

The home page plays `public/video/lab-tour.mp4` muted behind the headline, with `public/video/lab-tour-poster.jpg` as the still frame. To replace it, export an H.264 MP4 (about 6 MB or less, "fast start" on) and a poster JPG with the same names. Visitors can pause it or turn sound on; it does not autoplay for visitors who prefer reduced motion or have data saver on.

## Code and data

Add released code, datasets and demos to `src/content/resources.yaml`, or add `code:` / `data:` links to the paper. Both appear on the Code and data page.

## Site-wide details

`src/content/site.yaml` holds the lab name, tagline, address, rooms, phone numbers, email, affiliations and sponsor list. Changes appear on every page.

## Build messages

| Message | Meaning |
| --- | --- |
| `data does not match collection schema` | A field has the wrong type or value. The message names the entry and field. |
| `unknown theme "x"` | Theme ids must be one of the six domain ids listed above. |
| `refers to unknown publication "x"` | A news item or project lists a paper id that is not in `publications.yaml`. |
| `DOI ... is used by both` | Two records have the same DOI. Merge them. |
| `YAML error` | Usually an unquoted colon in a title, or wrong indentation. Quote the value. |
| `broken link` | A page links to a page that does not exist. |
| `warning ... photo ... missing` | The photo file is not in `public/images/people/`. Initials are shown. |
