#!/usr/bin/env node
/**
 * Mirror every public supreme-lab repository that has a project GitHub Pages
 * site on https://supreme-lab.github.io/<repository>/.
 *
 * We crawl the published URL rather than copying a source branch. This keeps
 * the mirror independent of whether the source is a branch, /docs, or a
 * GitHub Actions Pages build, and mirrors the rendered website users see.
 */
import { spawnSync } from "node:child_process";
import { promises as fs } from "node:fs";
import os from "node:os";
import path from "node:path";

const OWNER = "supreme-lab";
const PAGES_ORIGIN = "https://supreme-lab.github.io";
const OUTPUT_DIR = path.resolve("dist");
const EXCLUDED = new Set([
  // The organization homepage is built by this repository's Astro workflow.
  "supreme-lab.github.io",
  ...(process.env.PAGES_MIRROR_EXCLUDE ?? "")
    .split(",")
    .map((name) => name.trim())
    .filter(Boolean),
]);

const headers = {
  Accept: "application/vnd.github+json",
  "X-GitHub-Api-Version": "2022-11-28",
  ...(process.env.GITHUB_TOKEN
    ? { Authorization: `Bearer ${process.env.GITHUB_TOKEN}` }
    : {}),
};

async function githubJson(url) {
  const response = await fetch(url, { headers });
  if (!response.ok) {
    const detail = await response.text();
    const error = new Error(`GitHub API ${response.status} for ${url}: ${detail.slice(0, 300)}`);
    error.status = response.status;
    throw error;
  }
  return response.json();
}

async function listPublicRepositories() {
  const repositories = [];
  // The Pages namespace may be backed by either a GitHub organization or a
  // personal account. Try the organization endpoint first, then fall back to
  // the public-user endpoint when GitHub reports that no organization exists.
  let endpoint = `https://api.github.com/orgs/${OWNER}/repos?type=public&per_page=100&page=`;
  try {
    await githubJson(endpoint + "1");
  } catch (error) {
    if (error.status !== 404) throw error;
    endpoint = `https://api.github.com/users/${OWNER}/repos?type=owner&sort=full_name&per_page=100&page=`;
  }

  for (let page = 1; ; page += 1) {
    const batch = page === 1
      ? await githubJson(endpoint + "1")
      : await githubJson(endpoint + page);
    repositories.push(...batch.filter((repo) => !repo.private));
    if (batch.length < 100) break;
  }
  return repositories;
}

function projectPathFromPagesUrl(rawUrl, repositoryName) {
  let url;
  try {
    url = new URL(rawUrl);
  } catch {
    return null;
  }
  if (url.origin !== PAGES_ORIGIN) return null;
  const segments = url.pathname.split("/").filter(Boolean);
  if (segments.length !== 1) return null;
  const projectName = decodeURIComponent(segments[0]);
  if (projectName.toLowerCase() !== repositoryName.toLowerCase()) return null;
  return projectName;
}

async function getPagesSite(repository) {
  const endpoint = `https://api.github.com/repos/${OWNER}/${repository.name}/pages`;
  try {
    return await githubJson(endpoint);
  } catch (error) {
    // A 404 is the normal response for a repository without GitHub Pages.
    if (error.status === 404) return null;
    throw error;
  }
}

async function mirrorSite(repository, pages) {
  const projectPath = projectPathFromPagesUrl(pages.html_url, repository.name);
  if (!projectPath) {
    console.log(`SKIP ${repository.name}: Pages URL is not on the organization's project-site path (${pages.html_url ?? "no URL"}).`);
    return false;
  }

  const target = path.join(OUTPUT_DIR, projectPath);
  try {
    await fs.access(target);
    console.log(`SKIP ${repository.name}: dist/${projectPath} already exists; preserving the main site's files.`);
    return false;
  } catch {
    // Target does not exist; it is safe to populate it.
  }

  const temporaryRoot = await fs.mkdtemp(path.join(os.tmpdir(), "supreme-pages-"));
  try {
    const args = [
      "--recursive",
      "--level=inf",
      "--page-requisites",
      "--convert-links",
      "--adjust-extension",
      "--no-parent",
      "--domains=supreme-lab.github.io",
      "--no-host-directories",
      "--timeout=20",
      "--tries=2",
      "--quota=500m",
      "--no-verbose",
      `--directory-prefix=${temporaryRoot}`,
      `${PAGES_ORIGIN}/${encodeURIComponent(projectPath)}/`,
    ];
    const result = spawnSync("wget", args, { encoding: "utf8" });
    if (result.error) throw result.error;
    const downloadedIndex = path.join(temporaryRoot, projectPath, "index.html");
    try {
      await fs.access(downloadedIndex);
    } catch {
      const detail = (result.stderr || result.stdout || "").trim();
      console.log(`SKIP ${repository.name}: published site did not yield index.html${detail ? ` (${detail.slice(0, 240)})` : ""}.`);
      return false;
    }

    // wget can return a nonzero status for a missing optional linked resource;
    // a valid landing page is the minimum condition for including the site.
    await fs.cp(path.join(temporaryRoot, projectPath), target, {
      recursive: true,
      errorOnExist: true,
      force: false,
    });
    console.log(`INCLUDED ${repository.name}: ${pages.html_url}${result.status && result.status !== 0 ? " (some optional linked resources could not be fetched)" : ""}`);
    return true;
  } finally {
    await fs.rm(temporaryRoot, { recursive: true, force: true });
  }
}

async function main() {
  await fs.mkdir(OUTPUT_DIR, { recursive: true });
  const repositories = await listPublicRepositories();
  let discovered = 0;
  let included = 0;

  for (const repository of repositories) {
    if (EXCLUDED.has(repository.name)) continue;
    const pages = await getPagesSite(repository);
    if (!pages) continue;
    discovered += 1;
    if (await mirrorSite(repository, pages)) included += 1;
  }

  console.log(`GitHub Pages discovery complete: ${repositories.length} public repositories checked, ${discovered} Pages sites found, ${included} project sites mirrored.`);
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
