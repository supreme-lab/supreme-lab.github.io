# Automatic GitHub Pages to UTEP synchronization

The main GitHub Pages deployment assembles the SUPREME Lab homepage and discovers independently maintained project websites across the public `supreme-lab` GitHub organization. It checks GitHub's Pages configuration for each public repository and mirrors the **published website** (HTML and same-site assets) when its Pages URL is `https://supreme-lab.github.io/<repository>/`.

The discovery job runs on pushes to `main`, manual dispatch, and every 15 minutes. It does not copy arbitrary repositories or their source code. Repositories without GitHub Pages, Pages sites on custom domains, the organization homepage repository itself, and repositories whose path is already occupied by an in-repository site are skipped. The script reads the published URL, so it supports Pages sites built from a branch root, a `/docs` folder, or a GitHub Actions Pages build. It mirrors assets hosted under `supreme-lab.github.io`; externally hosted resources remain external links as they are on the published source site.

## Excluding a repository

If a public Pages site should not be mirrored, add its exact repository name to the comma-separated `PAGES_MIRROR_EXCLUDE` value in `.github/workflows/deploy.yml`. The main organization homepage repository is excluded automatically.

## One-time setup on moon2

The UTEP host uses the existing pull-based `~/deploy-supreme.sh` script to download the latest `gh-pages` output and synchronize it to `/var/www/vhosts/supremelab`. To make that existing deployment automatic, install a cron entry on `moon2.cs.utep.edu` once.

SSH into the UTEP host and edit your user crontab:

```bash
crontab -e
```

Add this line:

```cron
*/5 * * * * flock -n "$HOME/.deploy-supreme.lock" "$HOME/deploy-supreme.sh" >> "$HOME/deploy-supreme.log" 2>&1
```

The lock prevents overlapping deployments if a previous run is still in progress. The script runs as your account and uses the existing pull-from-GitHub approach, so the UTEP host does not need to accept inbound SSH connections from GitHub Actions.

Confirm the entry with:

```bash
crontab -l
```

Review deployment output with:

```bash
tail -n 50 "$HOME/deploy-supreme.log"
```

## Expected update delay

A change to a standalone repository is detected by the GitHub Actions poll (up to 15 minutes), then the UTEP host picks up the published `gh-pages` output on its five-minute poll. Allow roughly 20 minutes plus build and transfer time.

## Safety notes

- The mirroring job includes only public repositories whose GitHub Pages URL uses the organization's standard project-site path. It does not expose private repositories.
- The script mirrors the rendered website, not repository source, and caps each crawl at 10,000 files.
- If an in-repository standalone site already occupies a project path, it is preserved rather than overwritten.
- The existing UTEP deployment script intentionally avoids `rsync --delete`. This protects unrelated files in the UTEP document root, but means removed files can remain on UTEP until explicitly cleaned up. Do not add `--delete` unless the document root is confirmed to contain only files managed by this deployment.
