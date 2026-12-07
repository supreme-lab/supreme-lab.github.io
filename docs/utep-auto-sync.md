# Automatic GitHub Pages to UTEP synchronization

The main GitHub Pages deployment publishes the assembled site to the `gh-pages` branch. It rebuilds on pushes to `main` and every 15 minutes so independently maintained project sites are picked up without requiring a change to the main website repository.

The UTEP host already has `~/deploy-supreme.sh`, which downloads the latest `gh-pages` output and synchronizes it to `/var/www/vhosts/supremelab`. To make that existing pull-based deployment automatic, install a cron entry on `moon2.cs.utep.edu` once.

## One-time setup on moon2

SSH into the UTEP host and edit your user crontab:

```bash
crontab -e
```

Add this line:

```cron
*/5 * * * * flock -n "$HOME/.deploy-supreme.lock" "$HOME/deploy-supreme.sh" >> "$HOME/deploy-supreme.log" 2>&1
```

This checks for a new GitHub Pages publication every five minutes. The lock prevents overlapping deployments if a previous run is still in progress. The script runs as your account and uses the existing SSH-free pull-from-GitHub approach, so the UTEP host does not need to accept inbound SSH connections from GitHub Actions.

Confirm the entry with:

```bash
crontab -l
```

Review deployment output with:

```bash
tail -n 50 "$HOME/deploy-supreme.log"
```

## Expected update delay

The GitHub Pages build polls the standalone project repository every 15 minutes; UTEP polls the published `gh-pages` branch every five minutes. A change to a standalone project should therefore appear on UTEP within approximately 20 minutes, plus build and transfer time.

## Safety note

The existing deployment script intentionally avoids `rsync --delete`. This protects unrelated files in the UTEP document root, but means deleted files can remain on UTEP until they are explicitly cleaned up. Do not add `--delete` unless the document root has been confirmed to contain only files managed by this deployment.
