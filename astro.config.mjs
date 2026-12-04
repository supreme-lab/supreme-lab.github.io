// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';

// Where the site is served from.
//  - GitHub Pages organisation site (repo "supreme-lab.github.io"): SITE_URL=https://supreme-lab.github.io, BASE_PATH=/
//  - GitHub Pages project site (repo "website"):                       SITE_URL=https://supreme-lab.github.io, BASE_PATH=/website
//  - Dedicated UTEP SUPREME Lab host:                                 SITE_URL=https://supremelab.cs.utep.edu, BASE_PATH=/
// The deployment workflow sets these values for its target automatically.
const site = process.env.SITE_URL || 'https://supreme-lab.github.io';
const base = process.env.BASE_PATH || '/';

export default defineConfig({
  site,
  base,
  trailingSlash: 'always',
  build: { format: 'directory' },
  integrations: [sitemap()],
  prefetch: false,
  devToolbar: { enabled: false },
});
