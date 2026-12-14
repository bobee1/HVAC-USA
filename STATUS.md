# STATUS — ComfortRoute (comfortroute.us)

_Last updated: 2026-12-10_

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

- **Phase 4, batch 1 (complete):** city guides for the 50 largest U.S. cities (`/locations/{state}/{city}/`), 1,344–1,578 words each, 60%+ unique, linked from state pages, the Locations hub and nearby cities.

## Current (2026-12-10)

- **Live build: 167 pages** (166 in sitemap + 404): home, services index, locations index, 5 service hubs, 40 service pages, 51 state pages, 50 city pages, 10 city + service pages, 7 legal/info pages. Audit 0 failed.
- **City pages:** all 50 rebuilt to 2,000+ words with local research (see list below). Each has a neighborhoods/nearby-areas section and a "ZIP codes we serve" section (added 2026-12-10 from the Census 2020 ZCTA-to-place file; rerun `python3 src/add_zips.py` to regenerate).
- **City + service pages (Step 5 pilot, done):** furnace repair in Denver, Colorado Springs, Chicago, Philadelphia, Minneapolis, Portland, Houston, Milwaukee, Omaha; boiler repair in Chicago.
- **Research done 2026-12-09:** HVAC service taxonomy Sheet (19 groups, 136 micro-services, Semrush volume + KD) and US cities 5,000+ master list (4,876 cities, 1,575 towns/townships, 1,902 CDPs; Census 2024, 2020 base, ACS 2020-2024). See sections at the bottom.
- **Live 2026-12-13:** comfortroute.us on Cloudflare Pages (project comfortroute; pages.dev copy noindexed). Google Search Console + Bing Webmaster set up, sitemap submitted; GA4 G-V7Z674NXL0 on all pages (2026-12-14).
- **Waiting on the owner:** phone number (`src/data/site.json`), lead inbox email, Resend environment variables.

## City page upgrade (owner chose option C) — complete
Each of the 50 city pages is being rebuilt one at a time: Semrush demand and SERP, competitor pages, checked local facts (permits, utility rebates, climate, events), a city photo, and hand-written copy in `src/content/locations/{state}/{city}.html`. Research notes go in `research/cities/`.
- Done: **Houston** (2,588 words vs competitors ≈1,000–2,300), **Phoenix** (2,636 vs ≈650–1,200), **Los Angeles** (2,225 vs ≈1,100–1,250), **Dallas** (2,125 vs ≈966–1,405).
- San Antonio, TX — done 2026-12-06 (~2,336 words)
- New York City, NY — done 2026-12-06 (~2,550 words)
- Chicago, IL — done 2026-12-06 (~2207 words)
- Philadelphia, PA — done 2026-12-06 (~2169 words)
- San Diego, CA — done 2026-12-06 (~2102 words)
- Fort Worth, TX — done 2026-12-06 (~2081 words)
- Jacksonville, FL — done 2026-12-06 (~2099 words)
- Austin, TX — done 2026-12-06 (~2177 words)
- San Jose, CA — done 2026-12-06 (~2101 words)
- Charlotte, NC — done 2026-12-06 (~2071 words)
- Columbus, OH — done 2026-12-06 (~2010 words)
- Indianapolis, IN — done 2026-12-06 (~1915 words)
- San Francisco, CA — done 2026-12-06 (~2536 words)
- Seattle, WA — done 2026-12-06 (~2402 words)
- Denver, CO — done 2026-12-06 (~2190 words)
- Nashville, TN — done 2026-12-06 (~2122 words)
- Oklahoma City, OK — done 2026-12-06 (~2117 words)
- El Paso, TX — done 2026-12-06 (~2221 words)
- Las Vegas, NV — done 2026-12-06 (~2235 words)
- Boston, MA — done 2026-12-06 (~2178 words)
- Detroit, MI — done 2026-12-06 (~2017 words)
- Louisville, KY — done 2026-12-06 (~2087 words)
- Portland, OR — done 2026-12-06 (~2110 words)
- Memphis, TN — done 2026-12-06 (~2017 words)
- Baltimore, MD — done 2026-12-06 (~2297 words)
- Milwaukee, WI — done 2026-12-06 (~2326 words)
- Albuquerque, NM — done 2026-12-06 (~2340 words)
- Fresno, CA — done 2026-12-06 (~2180 words)
- Tucson, AZ — done 2026-12-06 (~2134 words)
- Sacramento, CA — done 2026-12-06 (~2049 words)
- Atlanta, GA — done 2026-12-06 (~2119 words)
- Kansas City, MO — done 2026-12-06 (~2047 words)
- Mesa, AZ — done 2026-12-06 (~2225 words)
- Raleigh, NC — done 2026-12-06 (~2113 words)
- Colorado Springs, CO — done 2026-12-06 (~2142 words)
- Miami, FL — done 2026-12-06 (~2180 words)
- Omaha, NE — done 2026-12-06 (~2117 words)
- Virginia Beach, VA — done 2026-12-06 (~2107 words)
- Long Beach, CA — done 2026-12-06 (~2116 words)
- Oakland, CA — done 2026-12-06 (~2205 words)
- Minneapolis, MN — done 2026-12-06 (~2061 words)
- Bakersfield, CA — done 2026-12-06 (~2049 words)
- Tulsa, OK — done 2026-12-06 (~2042 words)
- Tampa, FL — done 2026-12-06 (~2056 words)
- Aurora, CO — done 2026-12-06 (~2072 words)
- Arlington, TX — done 2026-12-06 (~2036 words)
- Next: the 50-city target is reached (all 50 pages in the queue below are done). Waiting on the owner to choose: Phase 4 batch 2 (cities 52–150) or Phase 5 (glossary and blog).
- Upgrade queue (population order; tick when done): ✓Chicago IL, ✓Philadelphia PA, ✓San Diego CA, ✓Fort Worth TX, ✓Jacksonville FL, ✓Austin TX, ✓San Jose CA, ✓Charlotte NC, ✓Columbus OH, ✓Indianapolis IN, ✓San Francisco CA, ✓Seattle WA, ✓Denver CO, ✓Nashville TN, ✓Oklahoma City OK, ✓El Paso TX, ✓Las Vegas NV, ✓Boston MA, ✓Detroit MI, ✓Louisville KY, ✓Portland OR, ✓Memphis TN, ✓Baltimore MD, ✓Milwaukee WI, ✓Albuquerque NM, ✓Fresno CA, ✓Tucson AZ, ✓Sacramento CA, ✓Atlanta GA, ✓Kansas City MO, ✓Mesa AZ, ✓Raleigh NC, ✓Colorado Springs CO, ✓Miami FL, ✓Omaha NE, ✓Virginia Beach VA, ✓Long Beach CA, ✓Oakland CA, ✓Minneapolis MN, ✓Bakersfield CA, ✓Tulsa OK, ✓Tampa FL, ✓Aurora CO, ✓Arlington TX
- Per-city method: Semrush Keyword Magic (built-in browser) for ac/hvac/furnace/heat terms → SERP via Keyword Overview → read top competitor page → verify local facts (utility rebates, city permits/licensing, climate records, storms) → Pexels photo → WebP → hand-written page in src/content/locations/<state>/<city>.html → build + audit 0 failed → screenshots → RECORD-REGISTER + STATUS → commit + push.

## Service expansion (2026-12-06)

- 5 category hubs live: cooling, heating, air quality, ductwork & ventilation, commercial.
- AC Maintenance page — done 2026-12-06 (~1708 words)
- Attic Fan Installation page — done 2026-12-06 (~1611 words)
- Furnace Tune-Up page — done 2026-12-06 (~1622 words)
- Whole House Dehumidifier page — done 2026-12-06 (~1627 words)
- Whole House Humidifier page — done 2026-12-06 (~1640 words)
- UV Light for HVAC page — done 2026-12-06 (~1933 words)
- Whole House Air Purifier page — done 2026-12-06 (~1856 words)
- Duct Sealing page — done 2026-12-06 (~1780 words)
- Ductwork Replacement page — done 2026-12-06 (~1806 words)
- HVAC Zoning System page — done 2026-12-06 (~1820 words)
- ERV/HRV Installation page — done 2026-12-06 (~1738 words)
- Boiler Installation page — done 2026-12-06 (~1684 words)
- Radiant Floor Heating page — done 2026-12-06 (~1686 words)
- Geothermal Heat Pump Installation page — done 2026-12-06 (~1785 words)
- Swamp Cooler Repair page — done 2026-12-06 (~1739 words)
- Commercial Refrigeration Repair page — done 2026-12-06 (~1696 words)
- Commercial HVAC Maintenance page — done 2026-12-06 (~1663 words)
- VRF Systems page — done 2026-12-06 (~1617 words)
- Walk-In Cooler Repair page — done 2026-12-06 (~1664 words)
- Make-Up Air Units page — done 2026-12-06 (~1647 words)
- Chiller Repair page — done 2026-12-06 (~1597 words)
- Rooftop HVAC Units page — done 2026-12-06 (~1598 words)
- Step 3 done 2026-12-06: 7 commercial pages (refrigeration, maintenance, VRF, walk-in, make-up air, chiller, RTU).
- Step 4 done 2026-12-06: folded sub-services into existing pages as sourced sections: window/through-wall AC (ac-repair), CO alarms + bath/kitchen exhaust fans (indoor-air-quality), unit/infrared heaters + building automation/VFDs (commercial-hvac), home energy audit/blower door (hvac-replacement), ice machines (commercial-refrigeration-repair). Already covered elsewhere: refrigerant leaks, heat exchangers, igniters/flame sensors, venting, condensate drains, capacitors/blower motors, static pressure, duct insulation, mold.
- Furnace repair Denver (/locations/colorado/denver/furnace-repair/) page — done 2026-12-06 (~2288 words)
- Furnace repair Chicago (/locations/illinois/chicago/furnace-repair/) page — done 2026-12-06 (~2035 words)
- Furnace repair Philadelphia (/locations/pennsylvania/philadelphia/furnace-repair/) page — done 2026-12-06 (~2023 words)
- Furnace repair Minneapolis (/locations/minnesota/minneapolis/furnace-repair/) page — done 2026-12-06 (~2027 words)
- Furnace repair Portland (/locations/oregon/portland/furnace-repair/) page — done 2026-12-06 (~2028 words)
- Furnace repair Colorado Springs (/locations/colorado/colorado-springs/furnace-repair/) page — done 2026-12-06 (~2002 words)
- Boiler repair Chicago (/locations/illinois/chicago/boiler-repair/) page — done 2026-12-06 (~2001 words)
- Furnace repair Houston (/locations/texas/houston/furnace-repair/) page — done 2026-12-06 (~2068 words)
- Furnace repair Milwaukee (/locations/wisconsin/milwaukee/furnace-repair/) page — done 2026-12-06 (~2008 words)
- Furnace repair Omaha (/locations/nebraska/omaha/furnace-repair/) page — done 2026-12-07 (~2010 words)
- Next: Step 5 next batch: furnace repair Indianapolis/Columbus/Detroit (Semrush checked), or other services

## Coming next (owner to choose order)

1. **ZIP code coverage:** done for the 50 city pages (2026-12-10). Repeat for each new city page.
2. **Gap service pages** from the taxonomy Sheet, built to `CONTENT-RULES.md`. Done: dryer vent cleaning, ice machine repair (2026-12-12). Next: gas fireplace repair, then oil furnace repair, chimney liner, mold in air ducts, range hood, whole house fan, blower door test).
3. **Phase 4, batch 2+:** next cities from the 5,000+ master list, ranked by population and climate.
4. **Step 5 next batch:** city + service pages (furnace repair Indianapolis, Columbus, Detroit — Semrush checked).
5. **Phase 5:** glossary (50+ terms) and blog. **Phase 6:** full-site audit, Lighthouse, launch checklist.

## How to build

```bash
python3 src/build.py   # writes /site
python3 src/audit.py   # must report 0 failed
```

## 2026-12-09: HVAC service taxonomy sheet
- Built a full taxonomy (19 groups, 136 micro-services) with Semrush US volume + KD for each target keyword: https://claude.ai/artifact/YG3ou3YnpxZMJ75JCgrrPG
- 87 new keyword lookups logged in research/taxonomy-keywords-2026-12-09.md
- Top gaps (no page, good volume, low KD): dryer vent cleaning, ice machine repair, gas fireplace repair, oil furnace repair, chimney liner installation, mold in air ducts, range hood installation, whole house fan installation, blower door test.

## 2026-12-09: US cities 5,000+ master list
- 4,876 incorporated cities at 5,000+ (Census Vintage 2024), plus 30 that were 5,000+ in 2020; 1,575 towns/townships (12 states); 1,902 unincorporated CDPs (ACS 2020-2024).
- Sources: Census sub-est2024.csv (2024 estimate + April 2020 base) and ACS 5-year 2020-2024 table B01003. File: research/data/us-cities-5000-2026-12-09.xlsx. Sheet: https://claude.ai/artifact/GCpb1vdiiDYRTWJkw2FzLw
