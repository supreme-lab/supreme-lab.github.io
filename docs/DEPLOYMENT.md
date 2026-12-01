# Deployment

The build output in `dist/` is plain HTML, CSS, fonts and images. It needs no server, database or paid service.

## GitHub Pages (recommended)

### Option A: organisation site at `https://supreme-lab.github.io/`

The lab already publishes project pages under `supreme-lab.github.io` (for example `/ai-in-the-loop/`). To serve this site at the root of that address:

1. In the `supreme-lab` GitHub organisation, create a repository named exactly `supreme-lab.github.io`.
2. Push this project to its `main` branch.
3. In the repository: Settings, Pages, Build and deployment, Source: **GitHub Actions**.
4. The workflow `.github/workflows/deploy.yml` builds and publishes on every push to `main`. The first run takes about two minutes.

Existing project pages keep working: a repository named `ai-in-the-loop` with Pages enabled is still served at `/ai-in-the-loop/`. Avoid naming a repository the same as a site section (`research`, `people`, `publications`, `news`, `projects`, `join`, `contact`, `resources`, `accessibility`).

### Option B: project site at `https://supreme-lab.github.io/website/`

Use any repository name and follow steps 2 to 4. The workflow reads the address and base path from GitHub (`actions/configure-pages`), so every link is prefixed with `/website/` automatically. Both layouts were tested with the link checker.

### Custom domain

To use a domain such as `supremelab.example.edu`, add it under Settings, Pages, Custom domain, and create the DNS record GitHub shows. The workflow picks up the new address automatically.

### Update the repository link

`source_repo` in `src/content/site.yaml` is set to `https://github.com/supreme-lab/supreme-lab.github.io`. Change it if you use another repository name.

## UTEP CS web directory

The same build works under the current address. On a computer with Node.js:

```bash
SITE_URL=https://www.cs.utep.edu BASE_PATH=/stalukder/supremelab npm run build
```

Then copy the contents of `dist/` into the web directory, replacing the old files only when you are ready to switch. Keep a backup of the old site first; this project does not modify the live site.

Notes for that server:

- Pages are folders with `index.html` (`/people/index.html`), which any web server serves at `/people/`.
- Configure the server's 404 page to `404.html` if the department allows it.
- Old addresses such as `people.html` and `publications.html` will stop working. If the server allows `.htaccess`, add redirects:

  ```
  Redirect 301 /stalukder/supremelab/people.html /stalukder/supremelab/people/
  Redirect 301 /stalukder/supremelab/publications.html /stalukder/supremelab/publications/
  Redirect 301 /stalukder/supremelab/projects.html /stalukder/supremelab/projects/
  Redirect 301 /stalukder/supremelab/news.html /stalukder/supremelab/news/
  Redirect 301 /stalukder/supremelab/gallery.html /stalukder/supremelab/people/
  Redirect 301 /stalukder/supremelab/contact.html /stalukder/supremelab/contact/
  ```

## Environment variables

| Variable | Used by | Default |
| --- | --- | --- |
| `SITE_URL` | build: canonical URLs, sitemap, social cards | `https://supreme-lab.github.io` |
| `BASE_PATH` | build: prefix for every link | `/` |
| `OPENALEX_API_KEY` | publication sync | none (OpenAlex skipped) |
| `SYNC_FIXTURE_DIR` | publication sync, offline testing | none |

## Requirements

Node.js 22.23 or newer (Astro 7 requires it). `.nvmrc` pins major version 22; the workflow uses the latest 22.x.
