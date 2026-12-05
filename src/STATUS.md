# STATUS — src/ (site source)

_Last updated: 2026-12-05_

## Previous
- `content/services/*.html`: 16 service pages. Service auto sections (sources, related, near you) and Service schema live in `build.py`. Audit now checks keyword placement, content words, sources, FAQs and in-text inbound links.
- `build.py`: generator. Page files in `content/` start with a `<!--meta {...} -->` JSON block (path, title, description, crumbs, schema_type). Tokens: `{{SERVICES_GRID}}`, `{{STATES_GRID}}`, `{{STATES_BY_DEMAND}}`, `{{CALL_BUTTON}}`, `{{FORM}}`, `{{CTA:text}}`, `{{IMG:name|alt[|eager]}}`, `{{LINK:/path/|anchor}}` (renders as plain text until that page exists), `{{BRAND}}`, `{{OWNER}}`, `{{UPDATED}}`.
- `audit.py`: self-audit (rules doc part 12). Must report 0 failed before every push.
- `data/`: `site.json` (brand, owner, phone), `services.json` (16, `live` flag), `states.json` (51, climate-demand group).
- `assets/`: `site.css` (inlined at build), `site.js`, WebP images, icons and OG image.
- `cf/`: Cloudflare `_headers` and `_redirects`.

## Current
- 78 pages built: home, hubs, 16 services, 51 states, trust/legal. `gen_states.py` builds state pages; audit includes 60% uniqueness check.

## Coming
- `gen_cities.py` for city pages in batches, with per-city data (county, ZIPs, climate, housing) and the same uniqueness gate.
