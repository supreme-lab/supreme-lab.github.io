/** Prefix an internal path with the configured base path so links work under nested deployments. */
const base = import.meta.env.BASE_URL.replace(/\/$/, '');

export function u(path = '/'): string {
  if (/^(https?:|mailto:|tel:|#)/.test(path)) return path;
  const clean = path.startsWith('/') ? path : `/${path}`;
  // Keep trailing slashes for directory-style routes, but not for files.
  const withSlash = /\.[a-z0-9]+$/i.test(clean) || clean.includes('#') || clean.includes('?') || clean.endsWith('/') ? clean : `${clean}/`;
  return `${base}${withSlash}`;
}

export function absolute(path: string, site: URL | undefined): string {
  return new URL(u(path), site).toString();
}
