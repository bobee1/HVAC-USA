# Record Register — ComfortRoute (comfortroute.us)

Every step taken on this project, in order. Newest entries at the bottom of each phase.
Status values: **Done** · **In progress** · **Planned** · **Blocked (needs owner)**.

| # | Date | Phase | Step | Status | Files / output | Notes |
|---|---|---|---|---|---|---|
| 1 | 2026-11-16 | 0 Plan | Nationwide HVAC build plan written | Done | Claude doc "Nationwide HVAC Local Services Website — Build Plan" | Market, geo gates, architecture, rollout |
| 2 | 2026-12-05 | 0 Setup | Confirmed Semrush logged in (built-in browser) and GitHub repo write access | Done | — | Repo `bobee1/HVAC-USA` was empty |
| 3 | 2026-12-05 | 0 Setup | Owner decisions: brand **ComfortRoute**, domain **comfortroute.us**, **own-business** call routing, owner **Anjam Javed** on legal pages | Done | `src/data/site.json` | comfortroute.us shown available on Spaceship ($4.14 first year) |
| 4 | 2026-12-05 | 0 Setup | Owner scope: HVAC + all sub-services, all US states and all cities (no exceptions) | Done | `research/keyword-map.md` | City pages published in data-driven batches |
| 5 | 2026-12-05 | 1 Research | Keyword research in Semrush (browser, US DB): seeds hvac, ac repair, furnace, heat pump, mini split, duct cleaning, ac installation | Done | `research/keywords-2026-12-05.md` | Easy targets (KD < 30) flagged |
| 6 | 2026-12-05 | 1 Research | Keyword map + sitemap plan (pillar, 16 services, states, cities, blog, glossary) | Done | `research/keyword-map.md` | One cluster = one URL |
| 7 | 2026-12-05 | 1 Data | Site, services (16) and states (50 + DC) data files | Done | `src/data/*.json` | Services/states have a `live` flag |
| 8 | 2026-12-05 | 1 Images | 5 Pexels photos picked, cropped, converted to WebP (640 + 1280 widths, all < 200 KB) | Done | `src/assets/img/*.webp` | Pexels license; no attribution shown |
| 9 | 2026-12-05 | 1 Build | Static generator (layout, nav, breadcrumbs, schema, sitemap, robots, manifest, headers) | Done | `src/build.py` | Links only to pages that exist |
| 10 | 2026-12-05 | 1 Build | Design system: inlined CSS, 1.4 KB deferred JS, system fonts, logo, favicon, app icons, OG image | Done | `src/assets/*` | Mobile sticky CTA under 960 px |
| 11 | 2026-12-05 | 1 Build | Contact form + Cloudflare Pages Function → Resend (TCPA consent, honeypot) | Done | `src/partials/form.html`, `functions/api/lead.js` | Needs env vars at deploy |
| 12 | 2026-12-05 | 1 Pages | Home page (pillar: "hvac services") | Done | `src/content/index.html` | ~1,750 words incl. cards; FAQ 7 |
| 13 | 2026-12-05 | 1 Pages | Services hub, Locations hub (51 states grouped by climate demand) | Done | `src/content/services.html`, `locations.html` | Cards link automatically once pages go live |
| 14 | 2026-12-05 | 1 Pages | About, Contact | Done | `about.html`, `contact.html` | Owner name shown on About |
| 15 | 2026-12-05 | 1 Legal | Disclaimer, Editorial policy, Privacy policy, Terms of use, Accessibility, 404 | Done | `src/content/*.html` | Federal + multi-state privacy/recording notes |
| 16 | 2026-12-05 | 1 QA | Automated audit: 130 checks, 0 failed (links, orphans, titles/metas, H1, headings, alt/size, schema @ids, FAQ visibility, banned wording, reading grade, word counts, duplicates, JS/image budgets) | Done | `src/audit.py` | Run after every build |
| 17 | 2026-12-05 | 1 QA | Browser test at 360 / 768 / 1280 px: no console errors, no horizontal scroll; fixed header CTA contrast | Done | — | Playwright + Chrome |
| 18 | 2026-12-05 | 1 Deploy | Commit and push Phase 1 to GitHub | Done | `bobee1/HVAC-USA` (main) | |
| 19 | — | 1 Launch | Phone number for site-wide call buttons | Blocked (needs owner) | `src/data/site.json` → `phone_display`, `phone_e164` | Until set, buttons say "Request HVAC service" and open the form |
| 20 | — | 1 Launch | Register comfortroute.us, connect Cloudflare Pages (output dir `site`), set RESEND_API_KEY / LEAD_TO_EMAIL / LEAD_FROM_EMAIL | Planned (owner) | — | See README |
| 21 | — | 2 Services | 16 service pages with competitor benchmarks (Semrush browser top 10) | Planned | `src/content/services/*.html` | Next phase |
