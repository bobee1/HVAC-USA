# STATUS — ComfortRoute (comfortroute.us)

_Last updated: 2026-12-05 (after Phase 3)_

Nationwide HVAC website covering HVAC and all its sub-services, in every US state and city. Static site, built from `src/` into `site/`, hosted on Cloudflare Pages. Calls route to the owner's business. Owner: Anjam Javed.

## Previous (done)

- **Phase 0, plan and setup:** build plan doc. Confirmed Semrush (browser) and GitHub access. Brand, domain, call model and owner decided.
- **Phase 1, foundation, core pages and legal (complete):**
  - Semrush keyword research (browser) and a keyword map for every planned URL.
  - Generator (`src/build.py`), design system, logo, icons, OG image, WebP images.
  - Pages: Home, Services hub, Locations hub, About, Contact (+ Resend form function), Disclaimer, Editorial policy, Privacy policy, Terms of use, Accessibility, 404.
  - sitemap.xml, robots.txt, web manifest, Cloudflare `_headers` and `_redirects`.
  - Audit: 130 checks, 0 failed. Responsive test at 360/768/1280 px passed.

- **Phase 2, service pages (complete):** 16 service pages, each benchmarked against the Semrush top 10. Service template with sources, related services, near-you state list and Service schema. In-text cross-links so each service page has 3+ inbound links. Audit: 435 checks, 0 failed.

- **Phase 3, state pages (complete):** 51 state pages from EIA heating data, licensing, efficiency rules, regional breakdowns and local copy; all 60%+ unique. Service pages expanded to competitor length and linked to states with "Local notes".

## Current

- Phases 1–3 are pushed to GitHub (78 pages).
- **Waiting on the owner:** a phone number (`src/data/site.json`), lead inbox email, domain registration, Cloudflare Pages connection and Resend environment variables.

## Coming next

1. **Phase 4+, city pages (all cities, in batches):** `/locations/{state}/{city}/`, each built from that place's own data and 60%+ unique.
2. **Phase 5, glossary (50+ terms) and blog** (cost guides and troubleshooting posts per the blog rules doc).
3. **Phase 6:** full-site audit, Lighthouse check and launch checklist.

## How to build

```bash
python3 src/build.py   # writes /site
python3 src/audit.py   # must report 0 failed
```
