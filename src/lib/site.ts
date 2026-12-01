import { readFileSync } from 'node:fs';
import { join } from 'node:path';
import { parse } from 'yaml';
import { z } from 'astro/zod';

const schema = z.object({
  name: z.string(),
  full_name: z.string(),
  tagline: z.string(),
  description: z.string(),
  university: z.string(),
  university_short: z.string(),
  department: z.string(),
  department_url: z.string().url(),
  director: z.string(),
  email: z.string().email(),
  lab_room: z.string(),
  pi_office: z.string(),
  pi_phone: z.string(),
  address: z.array(z.string()),
  department_phone: z.string(),
  department_email: z.string().email(),
  map_url: z.string().url(),
  github_org: z.string().url(),
  source_repo: z.string().url(),
  affiliations: z.array(z.object({ name: z.string(), url: z.string().url() })),
  sponsors: z.array(z.string()),
});

export type Site = z.infer<typeof schema>;
export const site: Site = schema.parse(parse(readFileSync(join(process.cwd(), 'src/content/site.yaml'), 'utf8')));
