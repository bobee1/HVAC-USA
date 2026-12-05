"""Builds the 51 state pages (/locations/{state}/) from src/data/states*.py + the EIA heating facts.
Every page combines hand-written state copy (climate, local issues, problems table), EIA facts,
licensing, efficiency region rules and city lists, with sentence variants chosen per state."""
import json, re, html, importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"

def _load(name):
    spec = importlib.util.spec_from_file_location(name, SRC / "data" / f"{name}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.S

DETAIL = {}
for part in "abcde":
    DETAIL.update(_load(f"states_{part}"))

_rs = importlib.util.spec_from_file_location("state_regions", SRC / "data" / "state_regions.py")
_rm = importlib.util.module_from_spec(_rs); _rs.loader.exec_module(_rm); REGIONS = _rm.R

EIA = {}
for line in (ROOT / "research/eia-state-heating-2026-12-05.txt").read_text().splitlines():
    if "::" in line:
        ab, facts = line.split("::", 1)
        EIA[ab.strip()] = [re.sub(r"^\s*[\d,]+\s+", "", f).strip() for f in facts.split("||") if f.strip()]

FUEL = {  # dominant primary heating fuel, from the EIA facts above
 **{k: "electric" for k in "AL AZ AR FL GA HI KY LA MS NC OR SC TN TX VA WA WV".split()},
 **{k: "gas" for k in "AK CA CO ID IL IN IA KS MI MN MO MT NE NV NJ NM NY OH OK PA RI SD UT WI WY".split()},
 **{k: "oil" for k in "ME NH VT".split()},
 **{k: "mixed" for k in "CT DE DC MD MA ND".split()},
}
FUEL_LABEL = {"electric": "Electricity (mostly heat pumps and electric furnaces)", "gas": "Natural gas", "oil": "Heating oil and propane", "mixed": "A mix of natural gas, electricity and heating oil"}

WIKI = {"Georgia": "Georgia_(U.S._state)", "Washington": "Washington_(state)", "New York": "New_York_(state)", "District of Columbia": "Washington,_D.C."}

def pick(options, key, salt=0):
    """Deterministic variant choice per state."""
    h = sum(ord(c) for c in key) + salt * 7
    return options[h % len(options)]

def fmt_list(items):
    return ", ".join(items[:-1]) + " and " + items[-1] if len(items) > 1 else items[0]

def build_state(st):
    ab, name, slug, demand = st["abbr"], st["name"], st["slug"], st["demand"]
    d = DETAIL[ab]; fuel = FUEL[ab]; facts = EIA.get(ab, [])
    c = d["cities"]; region = d["region"]; zones = d["zones"]
    the = "the District" if ab == "DC" else name
    nm = "Washington, D.C." if ab == "DC" else name
    path = f"/locations/{slug}/"
    place_word = "neighborhood" if ab == "DC" else "city"
    places = "neighborhoods" if ab == "DC" else "cities"
    V = lambda salt, opts: pick(opts, ab + str(salt), salt)

    key = {"electric": "electric", "gas": "natural gas", "oil": ("petroleum", "oil"), "mixed": ("natural gas", "electric")}[fuel]
    key = key if isinstance(key, tuple) else (key,)
    main_fact = next((f for f in facts if any(k in f.lower() for k in key) and "air condition" not in f.lower()[:30]), facts[0] if facts else "")

    # ---------- hero / quick answer
    img = {"Cooling-led": pick(["house-with-palm-trees-humid-climate", "technician-inspecting-home-ac-unit", "coastal-homes-with-palm-trees", "technician-testing-ac-coil-multimeter"], ab),
           "Heating-led": pick(["suburban-house-in-winter-snow", "snowy-neighborhood-street-winter", "heating-system-service-hands", "hand-turning-radiator-valve"], ab),
           "Heating & cooling": pick(["heat-pump-outdoor-unit-on-wall", "heat-pump-beside-modern-home", "technician-checking-refrigerant-gauges"], ab),
           "Varies by region": pick(["heat-pump-beside-modern-home", "technician-checking-refrigerant-gauges", "technician-inspecting-home-ac-unit"], ab)}[demand]
    alts = {"house-with-palm-trees-humid-climate": f"Home surrounded by palm trees in a hot, humid climate like much of {nm}",
            "coastal-homes-with-palm-trees": f"Coastal homes with palm trees, typical of the warm parts of {nm}",
            "technician-inspecting-home-ac-unit": f"Technician inspecting a central air conditioner outside a home in {nm}",
            "technician-testing-ac-coil-multimeter": f"Technician testing an air conditioner with a multimeter during a {nm} service call",
            "suburban-house-in-winter-snow": f"Suburban house surrounded by snow during a {nm} winter",
            "snowy-neighborhood-street-winter": f"Snow-covered neighborhood street, the kind of winter {nm} furnaces are built for",
            "heating-system-service-hands": f"Technician servicing the controls of a home heating system in {nm}",
            "hand-turning-radiator-valve": f"Hand adjusting a hot-water radiator valve in an older {nm} home",
            "heat-pump-outdoor-unit-on-wall": f"Air-source heat pump mounted outside a home in {nm}",
            "heat-pump-beside-modern-home": f"Heat pump outdoor unit beside a modern home in {nm}",
            "technician-checking-refrigerant-gauges": f"Technician checking refrigerant gauges on an outdoor unit in {nm}"}

    need = {"Cooling-led": "long cooling seasons put air conditioners and heat pumps to work for most of the year",
            "Heating-led": "long heating seasons make furnace, boiler and heat pump reliability the top priority",
            "Heating & cooling": "real summers and real winters mean homes need dependable heating and cooling",
            "Varies by region": f"climates that change from one part of {the} to another call for different systems in different cities"}[demand]
    quick = (f"{{{{BRAND}}}} arranges HVAC services across {nm}, from {c[0]} and {c[1]} to small towns and rural areas. "
             f"" + (f"In {nm}, {need}. " if len(main_fact.split()) < 16 else "") + f"{main_fact} " + V(33, [f"Tell us your ZIP code and the problem, and we'll set up a local technician.", f"Send your {nm} ZIP code and what the system is doing to get started.", f"Share your ZIP code in {nm} and a short description to book service."]))

    intro_a = pick([
        f"HVAC services in {nm} look different from those in neighboring states. Climate, fuel prices, housing age and local rules all change which equipment makes sense and which repairs come up most. This page covers what drives heating and cooling work in {nm}, how homes here are heated, licensing and efficiency rules, and the {place_word}s we serve.",
        f"Heating and cooling a home in {nm} comes with its own set of problems and choices. The weather, the fuel most homes burn or plug into, the age of the housing and the rules contractors work under all shape the job. Below is a practical guide to HVAC services in {nm}, written for homeowners and businesses.",
        f"No two states use their HVAC systems the same way, and {nm} is no exception. What fails most often, which upgrades pay off and when to schedule service all depend on local climate and housing. Use this guide to HVAC services in {nm} to understand your system before you book a repair or replacement."], ab)

    # ---------- climate table
    region_txt = {"North": "North", "Southeast": "Southeast", "Southwest": "Southwest"}[region]
    hp_rule = V(20, [f"Heat pumps sold in {nm} must meet at least 14.3 SEER2 and 7.5 HSPF2.", f"For new split heat pumps, the national floor of 14.3 SEER2 and 7.5 HSPF2 applies in {nm} too.", f"Any new split heat pump installed in {c[0]} must reach 14.3 SEER2 and 7.5 HSPF2 or better."])
    eff = {"North": V(21, [f"{nm} is in the federal North region, where a new split-system central air conditioner must reach at least 13.4 SEER2. {hp_rule}", f"Under federal rules for the North region, central air conditioners installed in {nm} need 13.4 SEER2 or better. {hp_rule}", f"New split AC systems in {c[0]} and the rest of {nm} must meet the North region minimum of 13.4 SEER2. {hp_rule}"]),
           "Southeast": V(22, [f"{nm} is in the federal Southeast region. New split AC systems under 45,000 Btu/h need at least 14.3 SEER2, and larger ones 13.8 SEER2. {hp_rule}", f"Southeast-region rules apply in {nm}: a new split central air conditioner under 45,000 Btu/h must reach 14.3 SEER2 (13.8 SEER2 if larger). {hp_rule}", f"Because {nm} falls in the Southeast region, new split AC units in {c[0]} under 45,000 Btu/h must hit 14.3 SEER2; bigger units need 13.8 SEER2. {hp_rule}"]),
           "Southwest": f"{nm} is in the federal Southwest region, which has the strictest AC rules. A new split-system central air conditioner under 45,000 Btu/h needs at least 14.3 SEER2, or 13.8 SEER2 if larger, and must also meet an EER2 minimum for peak-heat efficiency in places like {c[0]}. {hp_rule}"}[region]

    # ---------- fuel interpretation
    FS = {
     "electric": [
        [f"Because electricity heats most homes in {nm}, heat pumps do most of the work here.", f"Electricity is the main heating source in {nm}, which makes the heat pump the standard system from {c[0]} to {c[2]}.", f"In {nm}, most households heat with electricity, so heat pumps and electric backup heat are everyday equipment."],
        [f"One outdoor unit heats in winter and cools in summer, with electric strips covering cold snaps and defrost.", f"The same {nm} heat pump that cools in July heats in January, helped by backup strips on the coldest days.", f"Backup heat strips carry the load during defrost and the coldest {nm} mornings."],
        [f"Common {nm} heating calls involve backup heat running too often, ice that won't clear, or a failed defrost board.", f"When a heat pump in {c[1]} struggles, the cause is often low refrigerant, a defrost control or thermostat staging.", f"Most winter repairs in {nm} trace back to defrost controls, reversing valves or thermostats that call for backup heat too early."],
        [f"Swapping electric resistance heat for a variable-speed heat pump is one of the biggest savings open to {nm} homeowners.", f"A thermostat that locks out backup heat above a sensible outdoor temperature can cut {nm} winter bills noticeably.", f"Upgrading an older {nm} heat pump to an inverter model improves comfort in both seasons."]],
     "gas": [
        [f"Natural gas heats most homes in {nm}, so the gas furnace is the center of winter HVAC work.", f"In {nm}, most households burn natural gas for heat, mainly in furnaces and, in older homes, boilers.", f"Gas furnaces carry most of the heating load in {nm}, from {c[0]} to {c[2]}."],
        [f"Annual combustion checks of burners, flame sensor, venting and heat exchanger, plus a carbon monoxide test, keep {nm} gas systems safe.", f"A yearly {nm} furnace service should cover the burners, igniter, flame sensor, venting and a carbon monoxide test.", f"Before winter in {c[1]}, a technician should inspect the heat exchanger and vents and test for carbon monoxide."],
        [f"Typical no-heat calls in {nm} involve dirty flame sensors, failed igniters and pressure switch faults.", f"Blocked PVC vents on high-efficiency furnaces are a common winter problem in {nm}.", f"Igniters, flame sensors and inducer motors are the parts that fail most often in {nm} furnaces."],
        [f"At replacement time, {nm} homeowners choose between an 80% AFUE furnace, a 90%+ condensing furnace or a dual-fuel heat pump setup.", f"Many {nm} homes now pair a heat pump with the gas furnace, letting the furnace handle only the coldest days.", f"A condensing furnace or a dual-fuel heat pump are the two most common upgrades in {nm}."]],
     "oil": [
        [f"Heating oil and propane heat more homes in {nm} than in almost any other state.", f"Most of {the} has no natural gas service, so oil, propane and wood remain the main heat sources.", f"In {nm}, boilers and furnaces burning oil or propane still heat most homes."],
        [f"Oil burners in {nm} need yearly cleaning, a nozzle and filter change, and combustion tuning to avoid soot.", f"Annual {nm} oil-burner service prevents soot, lockouts and wasted fuel.", f"A fall tune-up of the oil burner, nozzle and filter keeps {c[0]}-area boilers running cleanly."],
        [f"Cold-climate heat pumps have become a popular way for {nm} homeowners to cut fuel use.", f"Many {nm} homes add ductless heat pumps and keep the boiler for the coldest nights.", f"Heat pump conversions are one of the fastest-growing HVAC jobs in {nm}."],
        [f"Propane and oil deliveries mean planning ahead matters in rural {nm}.", f"Keeping an eye on tank levels before a {nm} cold snap avoids emergency calls.", f"Wood and pellet stoves often supplement central heat in {nm} homes."]],
     "mixed": [
        [f"{nm} homes are split between fuels, so HVAC work here ranges from gas furnaces and boilers to heat pumps and oil burners.", f"There's no single dominant heating fuel in {nm}; gas, electricity and oil each heat a large share of homes.", f"Fuel use in {nm} is mixed, which makes it important to tell a technician exactly what you have."],
        [f"Gas systems need igniter and flame sensor checks, heat pumps need defrost and backup heat checks, and oil burners need nozzle and filter service.", f"Repairs in {c[0]} depend on the system: flame sensors on gas furnaces, defrost boards on heat pumps, nozzles on oil burners.", f"A {nm} technician who works on all three fuel types is especially valuable."],
        [f"Many {nm} homeowners are moving toward heat pumps, sometimes keeping gas or oil as backup.", f"Dual-fuel systems that pair a heat pump with an existing furnace or boiler are popular in {nm}.", f"Heat pump upgrades in {nm} often keep the old system as a backup for deep cold."],
        [f"Ask for a load calculation before choosing a new {nm} system.", f"Local utility rebates in {nm} can change which upgrade makes the most sense.", f"Compare operating costs for each fuel in {nm} before you replace equipment."]]}[fuel]
    fuel_txt = " ".join(V(10 + i, opts) for i, opts in enumerate(FS))

    # ---------- problems table
    rows = "".join(f'<tr><td>{p}</td><td>{w}</td><td>{{{{LINK:/services/{s}/|{SVC[s]}}}}}</td></tr>' for p, w, s in d["problems"])

    # ---------- licensing
    lic_type, lic_body, lic_note = d["lic"]
    if lic_type == "state":
        lic_intro = f"<p>{lic_note}</p><p><strong>Who licenses HVAC work in {nm}:</strong> {lic_body}.</p>"
    else:
        lic_intro = f"<p>{lic_note}</p><p><strong>Where to check:</strong> {lic_body}.</p>"
    lic_short = lic_body.split(" (")[0].split(" — ")[0]
    lic_steps = f"<ul class=\"checks\"><li>Get the license number and look it up with {lic_short}{' or your local building department' if lic_type=='local' else ''}.</li><li>For {c[0]} and other {nm} {places}, ask who pulls the mechanical permit.</li><li>Ask for EPA Section 608 certification and proof of insurance.</li></ul>"
    _unused = pick([
        f"<ol class=\"steps\"><li><strong>Ask for the license number</strong> and the exact business name before work starts.</li><li><strong>Search it</strong> on the licensing agency's website{' or with your city or county building department' if lic_type=='local' else ''} to confirm it's active and covers HVAC work in {nm}.</li><li><strong>Confirm insurance</strong>: general liability and workers' compensation.</li><li><strong>Check EPA Section 608 certification</strong> for anyone handling refrigerant.</li><li><strong>Make sure permits are pulled</strong> for equipment replacements, as {nm} jurisdictions typically require.</li></ol>",
        f"<ul class=\"checks\"><li>Get the contractor's license number in writing and look it up yourself, not through a link they send.</li><li>Match the business name on the license to the name on your quote.</li><li>Ask who will pull the mechanical permit for a replacement in your {nm} city or county.</li><li>Ask for proof of insurance and EPA Section 608 certification for refrigerant work.</li><li>Get a written quote listing model numbers, efficiency ratings and warranty terms.</li></ul>"], ab)

    # ---------- seasonal checklist
    seas = {
     "Cooling-led": [("Late winter (Feb–Mar)", f"Book the AC or heat pump tune-up before {c[0]}'s first heat wave, and clear the condensate drain."),
                     ("Summer", V(40, ["Change filters monthly, keep the outdoor unit rinsed and clear, and watch for water near the air handler.", f"In {nm}'s peak heat, check the filter every month and look for water around the indoor unit.", f"Keep the {c[2]} outdoor unit clear of leaves and clippings and swap filters monthly."])),
                     ("Storm season", "Turn the system off before severe storms if you can, and have flooded or surge-hit equipment checked before restarting."),
                     ("Winter", f"Test heat pump heat and backup strips before the first cold snap in {c[1]}.")],
     "Heating-led": [("Early fall (Sep–Oct)", f"Book the furnace, boiler or heat pump service before {c[0]}'s first hard freeze."),
                     ("Winter", V(41, ["Keep vents, intake pipes and outdoor units clear of snow and ice, and check filters monthly.", f"After each {nm} snowstorm, clear furnace intake and exhaust pipes and the outdoor unit.", f"Snow and ice around vents shut down high-efficiency furnaces, so clear them after storms in {c[2]}."])),
                     ("Spring", f"Schedule the AC check before summer humidity arrives in {c[1]}."),
                     ("Any time", "Test carbon monoxide alarms monthly and replace their batteries yearly.")],
     "Heating & cooling": [("Spring (Mar–Apr)", f"Cooling tune-up before {c[0]}'s summer heat, plus a drain-line cleaning."),
                           ("Fall (Sep–Oct)", f"Heating tune-up before the first frost in {c[1]}. Heat pumps need both visits."),
                           ("Summer", V(42, ["Monthly filter checks and a clear outdoor unit.", f"Check filters monthly through the {nm} summer.", f"Keep plants and debris away from the outdoor unit in {c[2]}."])),
                           ("Winter", V(43, ["Watch for constant backup heat and ice that doesn't clear on heat pumps.", f"In a {nm} cold snap, constant 'aux heat' or ice that won't melt means it's time to call.", f"Heat pumps in {c[1]} should defrost on their own; thick ice needs a technician."]))],
     "Varies by region": [("Spring", f"Cooling tune-up in hot areas such as {c[0]} before peak season."),
                          ("Fall", f"Heating service in colder areas, such as the higher-elevation parts of {nm}, before the first freeze."),
                          ("Fire or storm season", "Upgrade filters and seal leaks when smoke or dust is a risk."),
                          ("Year-round", "Check filters monthly and keep outdoor units clear of debris and snow.")]}[demand]
    extra = {0: f" That matters most in {c[2]}.", 1: f" {nm} contractors fill up fast once the season turns.", 2: ""}
    seas_html = "".join(f"<li><strong>{a}:</strong> {b}{extra[(i + len(nm)) % 3]}</li>" for i, (a, b) in enumerate(seas))

    # ---------- nearby states (in-text links)
    nb = [x for x in NEIGHBORS.get(ab, [])][:5]
    nb_states = [BY_ABBR[x] for x in nb]
    anchors = ["HVAC services in {n}", "{n} HVAC services", "heating and cooling in {n}", "HVAC help in {n}"]
    nb_links = [f"{{{{LINK:/locations/{x['slug']}/|{anchors[(i + len(ab)) % 4].format(n=x['name'] if x['abbr']!='DC' else 'Washington, D.C.')}}}}}" for i, x in enumerate(nb_states)]
    if nb_links:
        nb_html = f"<h2>HVAC service near {nm}</h2><p>Live near a state line? We also arrange {fmt_list(nb_links)}. Climate, licensing and fuel mix change across the border, so each state has its own guide.</p>"
    else:
        nb_html = f"<h2>HVAC service across {nm}</h2><p>Because {nm} has no land border with another state, local knowledge matters even more. Shipping times for parts, fuel delivery and travel to remote communities all affect how quickly equipment can be repaired, so plan maintenance ahead of the season that works your system hardest.</p>"

    # ---------- cities
    guides = dict(CITY_LINKS.get(ab, []))
    city_list = "".join((f'<li><a href="{guides[x]}">{x}</a></li>' if x in guides else f"<li><span>{x}</span></li>") for x in c)
    gl = [f"{{{{LINK:{p}|HVAC services in {n}}}}}" for n, p in CITY_LINKS.get(ab, [])]
    guide_html = (f"<p>Detailed city guides for {nm}: {fmt_list(gl)}. Each covers local climate, utilities, neighborhoods and common problems.</p>" if gl else "")

    # ---------- FAQ
    heat_q = " ".join(f for f in facts if any(w in f.lower() for w in ("natural gas", "electric", "petroleum", "oil", "propane")))[:600] or main_fact
    hp_ans0 = {"electric": f"Yes. Heat pumps are already the most common heating system in {nm}, and modern variable-speed models cut heating and cooling costs compared with older units and electric resistance heat.",
              "gas": f"Often, yes. Many {nm} homeowners pair a heat pump with an existing gas furnace (dual fuel), so the heat pump handles mild weather and the furnace covers the coldest days. Cold-climate models extend how far the heat pump can go on its own.",
              "oil": f"Yes, for many homes. Cold-climate heat pumps can cut heating oil and propane use sharply in {nm}, and many homeowners keep the boiler for the coldest nights.",
              "mixed": f"For many {nm} homes, yes, either as the main system or paired with an existing gas or oil system. A load calculation and the model's cold-weather rating decide the best setup."}[fuel]
    hp_ans = V(30, [hp_ans0, f"{hp_ans0.split('. ')[0]}. In {c[0]} and similar {nm} {places}, the right model depends on your winter low and your ductwork.", f"{hp_ans0.split('. ')[0]}. Ask a {nm} installer to size it with a load calculation for your home in {c[1]} or wherever you live."])
    maint_ans = {"Cooling-led": f"In {nm}, book the cooling tune-up in late winter or early spring, before the long cooling season, and check filters monthly. Heat pumps also benefit from a fall visit.",
                 "Heating-led": f"Book heating service in early fall before {nm}'s cold sets in, and an AC check in spring. Heat pumps and boilers should be serviced every year.",
                 "Heating & cooling": f"Twice a year in {nm}: a cooling check in spring and a heating check in fall. Heat pumps run all year, so both visits matter.",
                 "Varies by region": f"It depends on where you are in {nm}: hot areas should prioritize a spring cooling tune-up, and colder areas a fall heating service. Many homes benefit from both."}[demand]
    maint_ans = V(31, [maint_ans, maint_ans.replace(f"In {nm}", f"For homes in {c[0]} and the rest of {nm}") if f"In {nm}" in maint_ans else maint_ans + f" That applies from {c[0]} to {c[-1]}.", maint_ans + f" Book early: {nm} contractors get busy at the start of each season."])
    faqs = [
        (f"Do you provide HVAC services everywhere in {nm}?", V(32, [f"Yes. We take requests from every part of {nm}, including {fmt_list(c[:4])}, smaller towns and rural areas.", f"Yes. From {c[0]} and {c[1]} to rural parts of {the}, send your ZIP code and we'll match a local technician.", f"We cover all of {nm}: big {places} like {fmt_list(c[:3])} and every small town in between."])),
        (f"How are most homes in {nm} heated?", heat_q if heat_q else f"Heating fuels vary across {nm}."),
        (f"Do HVAC contractors need a license in {nm}?", lic_note),
        (f"When should I schedule HVAC maintenance in {nm}?", maint_ans),
        (f"Is a heat pump a good choice in {nm}?", hp_ans),
        (f"What HVAC problems are most common in {nm}?", "; ".join(f"{p.lower()} ({w.lower()})" for p, w, _ in d["problems"]).capitalize() + "."),
        (f"Which {places} in {nm} do you serve?", f"We serve {fmt_list(c)}, plus every other {place_word} and town in {the}."),
    ]
    faq_html = "".join(f'<details class="faq"><summary>{html.escape(q)}</summary>\n<div><p>{html.escape(a)}</p></div></details>\n' for q, a in faqs)

    facts_html = "".join(f"<li>{html.escape(f)}</li>" for f in facts)
    eia_url = f"https://www.eia.gov/states/{ab}/analysis"

    body = f'''<div class="wrap page-head split">
<div>
<h1>HVAC Services in {nm}</h1>
<p class="lead">Heating, cooling and indoor air quality service in {c[0]}, {c[1]}, {c[2]} and every other {nm} {place_word}, for homes and businesses.</p>
<div class="hero-cta">{{{{CALL_BUTTON}}}}</div>
</div>
<div>{{{{IMG:{img}|{alts[img]}|eager}}}}</div>
</div>

<div class="wrap narrow">
<div class="answer"><p><strong>Quick answer:</strong> {quick}</p></div>

<h2>How {nm}'s climate shapes heating and cooling</h2>
<p>{d["climate"]}</p>
<div class="tbl"><table>
<thead><tr><th scope="col">{nm} at a glance</th><th scope="col">Detail</th></tr></thead>
<tbody>
<tr><td>{nm} climate zones (IECC)</td><td>About zones {zones}</td></tr>
<tr><td>Federal AC efficiency region</td><td>{region_txt}</td></tr>
<tr><td>{ab} HVAC demand pattern</td><td>{demand}</td></tr>
<tr><td>Top heating fuel in {nm}</td><td>{FUEL_LABEL[fuel]}</td></tr>
<tr><td>Main {places}</td><td>{fmt_list(c[:6])}</td></tr>
</tbody></table></div>

<h2>HVAC needs across {nm}</h2>
<p>{pick([f"HVAC needs shift from one part of {nm} to another.", f"Conditions vary across {the}, and so does the HVAC work.", f"Each part of {nm} puts different demands on heating and cooling equipment."], ab, 3)}</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Area of {nm}</th><th scope="col">What shapes HVAC work there</th></tr></thead>
<tbody>{"".join(f"<tr><td>{a}</td><td>{b[0].upper()+b[1:]}</td></tr>" for a, b in REGIONS[ab])}</tbody></table></div>

<h2>How homes in {nm} are heated and cooled</h2>
<p>The U.S. Energy Information Administration (EIA) reports these figures for {nm} households:</p>
<ul class="checks">{facts_html}</ul>
<p>{fuel_txt}</p>

<h2>Common HVAC problems in {nm}</h2>
<p>{d["local"]}</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Problem</th><th scope="col">Where it shows up</th><th scope="col">What helps</th></tr></thead>
<tbody>{rows}</tbody></table></div>

{{{{CTA:{V(44, [f"Need heating or cooling help in {nm}? Send your ZIP code and the problem.", f"System acting up in {c[0]} or anywhere in {nm}? Request service.", f"Get a local {nm} HVAC technician on the problem."])}}}}}
</div>

<section class="sec"><div class="wrap">
<h2>HVAC services in {nm}</h2>
<p>Every service below is available across {nm}, from {c[0]} to the smallest towns.</p>
{{{{SERVICES_GRID}}}}
</div></section>

<div class="wrap narrow">
<h2>HVAC license requirements in {nm}</h2>
{lic_intro}
<p>To check an HVAC license in {nm}:</p>
{lic_steps}

<h2>Efficiency standards and rebates in {nm}</h2>
<p>{eff}</p>
<p>For {nm} rebates, check your utility and the <a href="https://www.dsireusa.org/" rel="noopener">DSIRE database</a> for {nm} programs before you buy.</p>

<h2>Seasonal HVAC checklist for {nm}</h2>
<ul>{seas_html}</ul>

<h2>{"Neighborhoods" if ab=="DC" else "Cities"} we serve in {nm}</h2>
<p>We arrange HVAC service in {fmt_list(c[:3])} and across {the}, including:</p>
<ul class="pills">{city_list}</ul>
{guide_html}
<p>Don't see your {place_word}? We cover all of {nm}. Send your ZIP code with your request.</p>

{nb_html}

{{{{CTA:{V(45, [f"Ready to book HVAC service in {nm}? Request a local technician.", f"Book heating, cooling or air quality service in {c[1]} and across {nm}.", f"Tell us your {nm} ZIP code to schedule HVAC service."])}}}}}

<h2>HVAC questions for {nm}</h2>
{faq_html}
<h2>Sources</h2>
<ul class="sources">
<li><a href="{eia_url}" rel="noopener">U.S. Energy Information Administration: {nm} state energy profile analysis</a></li>
<li><a href="https://www.energy.gov/eere/buildings/appliance-and-equipment-standards-program" rel="noopener">DOE efficiency standards ({region} region) for {nm}</a></li>
<li><a href="https://www.dsireusa.org/" rel="noopener">DSIRE incentives search for {nm}</a></li>
</ul>
<p class="note">Last reviewed {{{{UPDATED}}}}. {nm} rules change; confirm with the agency above. General information only (<a href="/editorial-policy/">editorial policy</a>).</p>
</div>
'''
    title = f"HVAC Services in {nm} | AC, Heating & Repair | ComfortRoute"
    if len(title) > 60:
        title = f"HVAC Services in {nm}: AC & Heating | ComfortRoute"
    if len(title) > 60:
        title = f"HVAC Services in {nm} | ComfortRoute"
    desc = f"HVAC services in {nm}: AC, furnace and heat pump repair, installs and tune-ups in {c[0]}, {c[1]} and statewide. Licensing, rebates and local tips."
    if len(desc) > 155:
        desc = f"HVAC services in {nm}: AC, furnace and heat pump repair, installs and tune-ups in {c[0]} and statewide, plus licensing and rebates."
    if len(desc) > 155:
        desc = f"HVAC services in {nm}: repair, installs and tune-ups in {c[0]} and statewide, plus licensing, rebates and local tips."
    wiki = WIKI.get(name, name.replace(" ", "_"))
    return {"path": path, "title": title, "description": desc, "keyword": f"hvac services in {nm.lower()}",
            "crumbs": [["Locations", "/locations/"], [nm, path]], "body": body, "src": "src/gen_states.py",
            "location": {"name": nm, "wiki": f"https://en.wikipedia.org/wiki/{wiki}", "type": "City" if ab == "DC" else "State"},
            "citations": [[f"EIA: {nm} state energy profile", eia_url], ["DOE: Appliance and equipment standards", "https://www.energy.gov/eere/buildings/appliance-and-equipment-standards-program"], ["DSIRE", "https://www.dsireusa.org/"]]}

SVC = {}
CITY_LINKS = {}
NEIGHBORS = json.loads((ROOT / "src/data/state_neighbors.json").read_text())
BY_ABBR = {}

def state_pages(states, services):
    SVC.update({s["slug"]: s["name"] for s in services})
    BY_ABBR.update({s["abbr"]: s for s in states})
    return [build_state(s) for s in states]
