# Content rules for new service pages — ComfortRoute

_Set 2026-12-12, after the dryer vent cleaning page. Apply to every new service, sub-service and micro-service page._

## 1. Research before writing
1. **Semrush in the built-in browser only** (never the Semrush MCP connector).
   - Keyword Magic Tool, US database: the head term, then the questions for it (e.g. "how often…", "cost", "signs").
   - Keyword Overview: volume, KD, intent and the keyword clusters.
2. **Pick one primary keyword** per page: the highest-volume term with commercial or transactional intent that names the service (e.g. `dryer vent cleaning`). Never target the same primary keyword on two pages.
3. **Pick 6–12 secondary keywords and questions** (service, cost, near me, how often, signs, DIY, commercial, local). Each becomes an H2, a table, an FAQ or a sentence.
4. **Check the top 10 Google results** (WebSearch) and open at least 3 competing pages: 2 provider service pages + 1 guide or cost page. Record each page's word count, H2s and topics.
5. **Log it** in `research/service-pages/<slug>.md`: volumes, KD, the competitors' word counts and headings, and the sources used.

## 2. Length: set by the topic, never thinner than competitors
- Target = the longest competing service page + every subtopic that searchers ask about (from step 1.3), whichever is longer.
- Floor: 2,000 content words for a new service page. Don't pad. If the topic needs more (cost tables, codes, commercial use), write more.
- Every section must answer a real search question. No filler intros or repeated points.

## 3. Facts
- Every number, code rule, statistic or credential comes from a primary source: a government agency, a code body (ICC/IRC, a state code), NFPA/USFA, a standards group (UL, ASHRAE, ACCA, NADCA, CSIA) or the maker's manual.
- Cost figures come only from a named cost source (Angi, HomeAdvisor, Fixr), stated as national averages and attributed in the text.
- Each source goes in the page's `citations` meta, which renders as the Sources list.
- Never invent facts, prices, durations or local details. If it can't be verified, leave it out.
- No licensing or certification claims about ComfortRoute or its partners. Keep the banned phrases out: "certified technician", "24-hour", "around the clock", "any hour" and the rest of the BANNED list in `audit.py`.
- Emergency wording: no 24/7 badge. Say that how soon help comes depends on local technician availability.

## 4. On-page SEO checklist
| Item | Rule |
|---|---|
| Title | 60 characters or less; primary keyword first |
| Meta description | 70–155 characters; includes the keyword and a benefit |
| H1 | One only, with the keyword (e.g. "Dryer Vent Cleaning Services") |
| Quick answer | 40–60 words, directly under the hero |
| Keyword placement | In the first 100 words and in at least one H2 |
| Headings | H2 → H3 order with no skipped levels; each H2 targets a secondary keyword or question |
| FAQ | 5–7 questions taken from Semrush questions / People Also Ask; FAQ schema is automatic |
| Schema entities | `about_entity` + 2–4 `mentions` with Wikipedia `sameAs` links |
| Terms | A "terms explained" list with 5–7 terms (semantic coverage) |
| Breadcrumb | Services → category hub → page |
| Reading level | Flesch-Kincaid grade 9 or lower; short sentences |

## 5. Standard section order (adapt per topic)
1. Quick answer + intro
2. Why it matters (stats from primary sources, in a table)
3. Warning signs (checklist)
4. How often / when you need it (table by situation)
5. CTA
6. What the service includes (checklist)
7. How the process works (steps)
8. Cost (attributed table + cost factors)
9. Code and standards (table)
10. Problems often found
11. DIY vs. professional
12. Commercial / multi-family use
13. Safety notes (CO, electrical, refrigerant, as relevant)
14. How to choose a company (questions to ask)
15. Prevention between visits
16. Terms explained
17. Local note (2–3 state links; climate-specific facts only)
18. CTA
19. FAQ (5–7)
20. Sources (automatic from `citations`)

## 6. Images
- Pexels only. Landscape, cropped 4:3, exported as WebP at 640 and 1280 px, each under 200 KB (`/home/claude/work/img.py`).
- The photo must show the actual subject (e.g. a home laundry room for dryer vents).
- No readable brand logos, labels or stickers: blur them before export.
- File name and alt text describe the photo in plain words.

## 7. Internal linking
- **Inbound:** 3 or more in-text links from related pages (related service pages, the category hub's quick answer and "which service" table, maintenance or commercial pages). Add the page to `src/data/services.json` so it appears in the hub and service grids.
- **Outbound:** the hub (via the breadcrumb), 3+ related services in the text, 2–3 state pages in the local note, and contact via the CTAs.
- Anchor text: descriptive (e.g. "dryer vent cleaning", "ductwork repair and replacement"), never "click here".

## 8. Finish
1. `python3 src/build.py` and `python3 src/audit.py`: 0 failed.
2. Screenshots at mobile, tablet and desktop widths: no horizontal scroll and no console errors.
3. Update the taxonomy Sheet row (On site = Page, latest volume and KD).
4. Record Register row, STATUS.md line, research log.
5. Commit and push to github.com/bobee1/HVAC-USA.
