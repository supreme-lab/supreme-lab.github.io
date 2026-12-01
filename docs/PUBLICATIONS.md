# Publication sync

The goal: when a new paper becomes public, one command finds it and proposes it for the site, and nothing appears on the site until a person approves it.

```bash
npm run sync-publications        # query DBLP and OpenAlex, write data/sync/review.yaml
# open data/sync/review.yaml, set approve: true on the entries you want
npm run review-publications      # apply approved entries to src/content/publications.yaml
npm run build                    # validate and build
```

## Which sources, and why

| Source | Used? | Notes |
| --- | --- | --- |
| **DBLP** | Yes, primary | Curated computer-science bibliography. Each author has a stable id (Dr. Talukder: `203/0239`), so matches are reliable. No key. Misses venues outside computer science (ANS Transactions, some journals and book chapters). |
| **OpenAlex** | Yes, secondary | Broad coverage including journals outside computer science, linked to ORCID. Since February 2026 it requires a free API key, with a daily free allowance. Author disambiguation is automatic and sometimes wrong, so name-only matches are always flagged. |
| **Crossref** | Yes, for details | Used to fill venue, pages, volume and month for new records with a DOI. Only covers works with a Crossref DOI. No key. |
| **ORCID** | Indirectly | Used through OpenAlex as the identifier that finds each person. Querying ORCID directly only helps if every member keeps their ORCID record complete. |
| **Semantic Scholar** | No | Has a good API, mainly useful for citation counts and abstracts. It can be added as another source in `scripts/sync-publications.mjs` if the lab wants citation numbers. |
| **Google Scholar** | Through BibTeX export only | There is no official public API, and scraping breaks its terms of service and fails often. Instead, export BibTeX from Scholar and run `npm run import-bibtex -- file.bib`. |
| **BibTeX files** | Yes | Any export (Scholar, Zotero, ACM, IEEE, DBLP) goes through the same review queue. |

## Setup

1. **OpenAlex key** (optional but recommended). Create a free account at openalex.org and copy the key from openalex.org/settings/api.
   - Locally: `export OPENALEX_API_KEY=...` before running the sync. Do not commit the key.
   - On GitHub: Settings, Secrets and variables, Actions, new repository secret named `OPENALEX_API_KEY`.
   - Without a key the sync still runs with DBLP only and prints a warning.
2. **Lab authors**: edit `sync.config.yaml`. Add each member's ORCID and DBLP pid when you know them:

   ```yaml
   authors:
     - person: sajedul-talukder
       orcid: 0000-0001-8054-9770
       dblp: 203/0239
     - person: ismail-hossain
       dblp: 000/0000        # find it by searching the name on dblp.org
   ```

   Members without identifiers are still recognised by name in author lists.

## Inclusion rules

A candidate is proposed only if at least one lab member is an author.

- **Strong match**: the paper lists a configured ORCID, OpenAlex id or DBLP pid. Marked `confidence: high`.
- **Name-only match**: the author name equals a lab member's name or alias. Marked `confidence: check` with a flag, because another researcher may share the name. The test suite includes exactly this case.

Not every paper on an author's profile is automatically attributed to the lab: each candidate needs a person to approve it, and errata, editorials and other non-papers are dropped.

## How duplicates are detected

A candidate is compared with every existing record by, in order:

1. DOI (normalised, case-insensitive);
2. arXiv id;
3. title similarity (word overlap, ignoring case and punctuation), only between papers within one year of each other.

Candidates from DBLP and OpenAlex for the same paper are merged first, so the queue has one entry per paper.

The outcome for each candidate is one of:

| Action | Meaning | What `review-publications` does when approved |
| --- | --- | --- |
| `add` | Not on the site yet | Appends a new record with `themes: []` and the sources recorded |
| `update` | Already listed, and the source adds something | Fills only empty fields; never overwrites your edits |
| `update` (upgrade) | Listed as a preprint; a published version exists | Sets type, venue, status and DOI, keeps the arXiv id |
| `review` | Title is similar but not identical | Shows both for you to decide; apply as an update or delete the entry |
| (hidden) `same` | Nothing new | Not shown |

Preprints of papers already listed as published only add the arXiv link. Fields named in a record's `locked: [...]` list are never changed.

## Reviewing

`data/sync/review.yaml` lists each candidate with its flags. You can edit any candidate field before approving (venue names from databases are often abbreviated). Unapproved entries stay in the queue. To stop seeing a paper, delete its entry and add its DOI or exact title to `ignore` in `sync.config.yaml`.

`npm run review-publications -- --list` shows the queue without changing anything.

After approving, give each new record `themes`, and optionally `venue_short`, `summary` and `featured`, then run `npm run build`.

Each run also writes `data/sync/report-YYYY-MM-DD.md`, a readable summary.

## Scheduled runs

`.github/workflows/sync-publications.yml` runs every Monday and opens a pull request named "Publication sync: papers to review" containing the queue and report. It never changes `publications.yaml`; a person still approves entries and merges. You can also start it by hand from the Actions tab.

## Errors

- Network errors and rate limits are retried four times with increasing waits.
- If one source fails, the others still run; the problem is printed and written to the report.
- If every source fails, the script exits with code 2 and writes nothing.
- A wrong `person` id in `sync.config.yaml` stops the run with exit code 1 and a message.

## Testing without network access

```bash
npm test                                                     # unit tests (DOI/arXiv parsing, DBLP XML, OpenAlex mapping, matching, merging, BibTeX)
SYNC_FIXTURE_DIR=scripts/test/fixtures npm run sync-publications -- --dry-run   # full run against sample responses
```

The fixtures follow the response formats of DBLP person XML and the OpenAlex works API. The live APIs could not be reached from the environment where this was built, so the first real run should be watched; see [QA.md](QA.md).
