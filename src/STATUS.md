# STATUS — src/ (site source)

_Last updated: 2026-12-05_

## Previous
- `content/services/*.html`: 16 service pages. Service auto sections (sources, related, near you) and Service schema live in `build.py`. Audit now checks keyword placement, content words, sources, FAQs and in-text inbound links.
- `build.py`: generator. Page files in `content/` start with a `<!--meta {...} -->` JSON block (path, title, description, crumbs, schema_type). Tokens: `{{SERVICES_GRID}}`, `{{STATES_GRID}}`, `{{STATES_BY_DEMAND}}`, `{{CALL_BUTTON}}`, `{{FORM}}`, `{{CTA:text}}`, `{{IMG:name|alt[|eager]}}`, `{{LINK:/path/|anchor}}` (renders as plain text until that page exists), `{{BRAND}}`, `{{OWNER}}`, `{{UPDATED}}`.
- `audit.py`: self-audit (rules doc part 12). Must report 0 failed before every push.
- `data/`: `site.json` (brand, owner, phone), `services.json` (16, `live` flag), `states.json` (51, climate-demand group).
- `assets/`: `site.css` (inlined at build), `site.js`, WebP images, icons and OG image.
- `cf/`: Cloudflare `_headers` and `_redirects`.

- 78 pages after Phase 3: `gen_states.py` builds state pages; audit includes 60% uniqueness check.

## Current
- 128 pages built. `gen_cities.py` builds 50 city pages from `data/cities_a..e.py` + `research/cities-batch1-census.csv` (7 climate types, symmetric nearest-city links, City schema). `{{CITY_GUIDES}}` token renders the hub's city list; state pages link their city guides. Audit: city pages in the uniqueness gate and 1,200+ word check.

## Coming
- Batch 2 data files (`cities_f..`) for cities 52–150, then smaller places by state; add CSV rows and climate-type mapping in `gen_cities.KIND`.
