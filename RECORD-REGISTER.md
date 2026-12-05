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
| 21 | 2026-12-05 | 2 Research | Semrush (browser) top-10 SERP for all 16 service keywords; KD/volume re-checked for boiler (22.2K/12), thermostat installation (6.6K/50), indoor air quality services (8.1K/14), commercial hvac near me (8.1K/11) | Done | `research/serp-benchmarks-2026-12-05.md` | Competitor sites needed per-site browser approval, so content benchmarks came from search + fetch (Carrier, Indoor Temp, HomeGuide, Aire Serv) |
| 22 | 2026-12-05 | 2 Images | 6 more Pexels photos converted to WebP (thermostat, rooftop units, ducts, radiator valve, heat pump, coil test), all < 200 KB | Done | `src/assets/img/` | |
| 23 | 2026-12-05 | 2 Build | Service page template: Sources + last-reviewed note, related services (3), "{Service} near you" state pills, Service + HVACBusiness schema with about/mentions/citation | Done | `src/build.py` | State pills become links when state pages go live |
| 24 | 2026-12-05 | 2 Pages | 16 service pages written (1,000–1,280 content words each; quick answer, checklist, causes table, steps, gap sections, cost factors, DIY vs pro, rules/safety, 5–6 FAQs, sources) | Done | `src/content/services/*.html` | Keyword in title, meta, H1, first 100 words, an H2 (audited) |
| 25 | 2026-12-05 | 2 Links | In-text cross-links added so every service page has 3+ in-text inbound links | Done | home + service pages | New audit check |
| 26 | 2026-12-05 | 2 QA | Audit extended (service keyword placement, content word count, sources, FAQ count, in-text inbound links): 435 checks, 0 failed; browser check 360/768/1280 px, no console errors | Done | `src/audit.py` | Unverified Wikipedia entity links removed from schema |
| 27 | 2026-12-05 | 2 Deploy | Commit and push Phase 2 | Done | GitHub `main` | |
| 28 | 2026-12-05 | 3 Links | "Local note" paragraphs on all 16 service pages, each linking 2–5 relevant state pages | Done | `src/content/services/*.html` | Done in Phase 3 |
| 29 | 2026-12-05 | 3 Research | EIA state energy profiles read in the built-in browser (eia.gov approved by owner): household heating-fuel and AC facts for all 51 states | Done | `research/eia-state-heating-2026-12-05.txt` | Census API now needs a free key; not used |
| 30 | 2026-12-05 | 3 Research | Semrush (browser): state keyword patterns ("hvac license texas" 880/KD 20, "texas hvac license lookup" 260/KD 11, "hvac in texas" 320/KD 27; SERP = TDLR + directories) | Done | — | Licensing section added to every state page |
| 31 | 2026-12-05 | 3 Data | Per-state data: IECC zones, DOE efficiency region, licensing agency, 12 cities, hand-written climate + local copy, problems table, 3-area regional breakdown, neighboring states | Done | `src/data/states_*.py`, `state_regions.py`, `state_neighbors.json` | |
| 32 | 2026-12-05 | 3 Images | 4 more Pexels photos (winter homes, palm-tree/coastal homes) converted to WebP; images picked per state climate | Done | `src/assets/img/` | All < 200 KB |
| 33 | 2026-12-05 | 3 Build | State page generator with per-state sentence variants; Service schema with areaServed State/City + Wikipedia sameAs; 7 FAQs per state | Done | `src/gen_states.py`, `src/build.py` | |
| 34 | 2026-12-05 | 3 Pages | 51 state pages live (50 states + DC), ~1,020–1,290 body words each; states hub, home and service near-you lists now link to them | Done | `site/locations/*/` | |
| 35 | 2026-12-05 | 3 QA | New audit check: every location page 60%+ unique vs every other (5-word shingles). Result: lowest 60%, median ~64% | Done | `src/audit.py` | |
| 36 | 2026-12-05 | 3 Expansion | Service pages expanded to match competitors (Carrier ≈1,600–2,000 words): key-terms section, questions to ask, extra FAQs; extra sections on boiler repair and AC installation. Body copy now 1,224–1,619 words (≈1,500–1,900 rendered) | Done | `src/data/service_expansions.py`, service pages | |
| 37 | 2026-12-05 | 3 QA | Audit: 1,048 checks, 0 failed; browser test 360/768/1280 px, no console errors | Done | | |
| 38 | 2026-12-05 | 3 Deploy | Commit and push Phase 3 | Done | GitHub `main` | |
| 39 | — | 4 Cities | City pages `/locations/{state}/{city}/` for every US city/town, in batches | Planned | | Needs a full place list (Census API key recommended) |
