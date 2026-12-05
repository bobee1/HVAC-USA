# STATUS — ComfortRoute (comfortroute.us)

_Last updated: 2026-12-05_

Nationwide HVAC website covering HVAC and all its sub-services, in every US state and city. Static site, built from `src/` into `site/`, hosted on Cloudflare Pages. Calls route to the owner's business. Owner: Anjam Javed.

## Previous (done)

- **Phase 0, plan and setup:** build plan doc. Confirmed Semrush (browser) and GitHub access. Brand, domain, call model and owner decided.
- **Phase 1, foundation, core pages and legal (complete):**
  - Semrush keyword research (browser) and a keyword map for every planned URL.
  - Generator (`src/build.py`), design system, logo, icons, OG image, WebP images.
  - Pages: Home, Services hub, Locations hub, About, Contact (+ Resend form function), Disclaimer, Editorial policy, Privacy policy, Terms of use, Accessibility, 404.
  - sitemap.xml, robots.txt, web manifest, Cloudflare `_headers` and `_redirects`.
  - Audit: 130 checks, 0 failed. Responsive test at 360/768/1280 px passed.

## Current

- Phase 1 is pushed to GitHub.
- **Waiting on the owner:** a phone number (`src/data/site.json`), domain registration, Cloudflare Pages connection and Resend environment variables.

## Coming next

1. **Phase 2, service pages (16):** AC repair, HVAC repair, furnace repair, heat pump repair, emergency HVAC repair, AC installation, furnace installation, heat pump installation, HVAC replacement, mini split installation, HVAC maintenance, air duct cleaning, boiler repair, thermostat installation, indoor air quality, commercial HVAC. Each page gets a Semrush top-10 benchmark, 15+ term coverage, sources, FAQ and Service schema.
2. **Phase 3, state pages (51):** `/locations/{state}/`, each with that state's climate, efficiency region, fuel mix, licensing board, rebates and city list.
3. **Phase 4+, city pages (all cities, in batches):** `/locations/{state}/{city}/`, each built from that place's own data and 60%+ unique.
4. **Phase 5, glossary (50+ terms) and blog** (cost guides and troubleshooting posts per the blog rules doc).
5. **Phase 6:** full-site audit, Lighthouse check and launch checklist.

## How to build

```bash
python3 src/build.py   # writes /site
python3 src/audit.py   # must report 0 failed
```
