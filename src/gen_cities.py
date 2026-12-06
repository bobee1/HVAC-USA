"""Builds city pages (/locations/{state}/{city}/) from src/data/cities_*.py plus census figures
in research/cities-batch1-census.csv. Each page combines hand-written city copy (climate, housing,
local issues, problems, neighborhoods, utilities) with climate-type sections, computed figures
(population, density, growth, distances to nearby cities) and sentence variants chosen per city."""
import csv, html, hashlib, importlib.util, math, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"

def _load(name):
    spec = importlib.util.spec_from_file_location(name, SRC / "data" / f"{name}.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.C

DATA = {}
for part in "abcde":
    DATA.update(_load(f"cities_{part}"))

CENSUS = {}
for r in csv.DictReader(open(ROOT / "research/cities-batch1-census.csv")):
    CENSUS[(r["city"], r["st"])] = r

KIND = {}
for k, slugs in {
    "hot-humid": "houston-tx san-antonio-tx jacksonville-fl miami-fl tampa-fl",
    "hot-dry": "phoenix-az las-vegas-nv tucson-az mesa-az el-paso-tx fresno-ca bakersfield-ca sacramento-ca",
    "warm-humid": "dallas-tx fort-worth-tx arlington-tx austin-tx oklahoma-city-ok tulsa-ok atlanta-ga charlotte-nc raleigh-nc nashville-tn memphis-tn virginia-beach-va louisville-ky",
    "cold": "new-york-ny chicago-il philadelphia-pa boston-ma detroit-mi milwaukee-wi minneapolis-mn omaha-ne columbus-oh indianapolis-in baltimore-md kansas-city-mo",
    "mountain": "denver-co aurora-co colorado-springs-co albuquerque-nm",
    "marine": "seattle-wa portland-or san-francisco-ca oakland-ca san-jose-ca",
    "coastal-mild": "los-angeles-ca san-diego-ca long-beach-ca",
}.items():
    for s in slugs.split():
        KIND[s] = k

KIND_LABEL = {"hot-humid": "Hot and humid", "hot-dry": "Hot and dry (desert)", "warm-humid": "Hot summers, cool winters (humid)",
              "cold": "Cold winters, warm humid summers", "mountain": "High-altitude, dry, four seasons", "marine": "Mild marine (cool, wet winters)",
              "coastal-mild": "Mild coastal, hotter inland"}

WIKI = {"new-york-ny": "New_York_City", "los-angeles-ca": "Los_Angeles", "chicago-il": "Chicago", "houston-tx": "Houston", "philadelphia-pa": "Philadelphia",
        "san-antonio-tx": "San_Antonio", "san-diego-ca": "San_Diego", "dallas-tx": "Dallas", "indianapolis-in": "Indianapolis", "san-francisco-ca": "San_Francisco",
        "seattle-wa": "Seattle", "denver-co": "Denver", "oklahoma-city-ok": "Oklahoma_City", "las-vegas-nv": "Las_Vegas", "boston-ma": "Boston", "detroit-mi": "Detroit",
        "baltimore-md": "Baltimore", "milwaukee-wi": "Milwaukee", "atlanta-ga": "Atlanta", "miami-fl": "Miami", "minneapolis-mn": "Minneapolis"}

def h(s):
    return int(hashlib.md5(s.encode()).hexdigest(), 16)

def fmt_list(items):
    items = list(items)
    return ", ".join(items[:-1]) + " and " + items[-1] if len(items) > 1 else items[0]

def miles(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    d = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 3958.8 * 2 * math.asin(math.sqrt(d))

def util_short(u):
    s = u.split(" supplies")[0].split(" delivers")[0].split(" serves")[0].split(",")[0].split(" (")[0]
    return s.split(" and ")[0]

SVC = {}
STATES = {}
CITY_INDEX = {}   # state abbr -> [(name, path)]

# ---------------------------------------------------------------- per-kind copy pools
CLIMATE_X = {
 "hot-humid": ["In this kind of climate an air conditioner does two jobs: it lowers the temperature and pulls moisture out of the air. A system that is too big cools the house fast but shuts off before it removes enough humidity, which leaves rooms cool but clammy.",
               "Humidity is as important as heat here. Right-sized equipment with long, steady run times removes more moisture, and a variable-speed blower or whole-house dehumidifier can keep indoor humidity under about 50%.",
               "Because the cooling season runs most of the year, the condenser, blower and drain system work far more hours than they would up north, so parts wear out sooner and maintenance pays off faster."],
 "hot-dry": ["Dry heat lets the air conditioner focus almost entirely on lowering the temperature, but the extreme highs push compressors, capacitors and fan motors to their limits for months at a time.",
             "In desert heat the outdoor unit has to reject heat into air that may already be over 110°F. Clean coils, a correct refrigerant charge and shaded, well-ventilated equipment make a real difference to efficiency and lifespan.",
             "Low humidity also means evaporative (swamp) coolers can work, at least until monsoon or late-summer humidity rises. Many homes use them alongside or instead of refrigerated air."],
 "warm-humid": ["With hot, sticky summers and real winters, most homes here need a system that both cools and heats well. Heat pumps, or a gas furnace paired with central AC, are the usual setups.",
                "Summer humidity makes long, steady cooling cycles important, while winter cold snaps test heat pumps, backup heat and furnaces. Spring storms add hail, wind and power surges to the list.",
                "Both seasons matter, so twice-a-year maintenance is common: a cooling check in spring and a heating check in fall."],
 "cold": ["Here the heating system is the one that can't fail. A furnace or boiler that quits in January can lead to frozen pipes within hours, so fall service matters most.",
          "Long heating seasons mean burners, igniters, flame sensors, circulator pumps and vents get heavy use. High-efficiency furnaces also need their intake and exhaust pipes kept clear of snow and ice.",
          "Summers are shorter but humid enough that central AC or ductless cooling is now standard, especially for older residents during heat waves."],
 "mountain": ["Altitude changes how equipment behaves. Thinner air carries less oxygen for gas burners and less heat away from coils, so furnaces may need high-altitude setup and AC systems are sized with that in mind.",
              "Big daily temperature swings are normal: a cold morning can turn into a warm afternoon. Good thermostat settings and tight ducts help a system handle both without wasting energy.",
              "The air is dry most of the year, so static, dry skin and cracked woodwork in winter are common. A whole-house humidifier on the furnace is a popular addition."],
 "marine": ["Mild marine weather means heating is needed for much of the year but cooling only for short spells, which is why so many older homes were built without air conditioning.",
            "Heat pumps fit this climate well: they heat efficiently in mild, damp winters and provide cooling when rare heat waves arrive, all from one system.",
            "Damp air and long rainy seasons make ventilation and moisture control important, especially in older homes and basements."],
 "coastal-mild": ["Near the coast, ocean air keeps temperatures moderate, but a few miles inland the summer heat can be far higher. The same city can need very different systems in different neighborhoods.",
                  "Many older homes were built with only a wall or floor heater, and as heat waves have grown more common, homeowners are adding cooling, often with heat pumps that also replace the old heater.",
                  "Salt air near the beach corrodes outdoor coils and fins, so coated coils and regular rinsing help equipment last longer."],
}

HOUSING_X = {
 "hot-humid": ["Attic air handlers are common, and in summer attics can pass 130°F, so duct insulation and sealing matter. Condensate drain lines carry gallons of water a day and must stay clear.",
               "Most homes here are all-electric or use a gas furnace only for short winters, so the cooling side gets the most attention."],
 "hot-dry": ["Rooftop package units and attic air handlers face intense sun and heat. Ducts in hot attics can lose a large share of their cooling before it reaches the rooms.",
             "Shade for the condenser, sealed ducts and attic insulation are some of the best upgrades in desert heat."],
 "warm-humid": ["Crawlspace and attic ducts are both common, and each can leak or sweat. Two-story homes often need a second system or zoning to keep the upper floor comfortable.",
                "Gas furnaces with central AC and all-electric heat pumps are both widely used, so technicians here work on every system type."],
 "cold": ["Basements usually hold the furnace or boiler, and many older homes still use radiators or baseboard heat with no ductwork for cooling.",
          "Ductless mini splits and high-velocity systems are common ways to add cooling to older homes without major remodeling."],
 "mountain": ["Gas furnaces are the norm, often in basements, and many older homes added central air only recently or still rely on evaporative coolers.",
              "Hail can damage outdoor coils, so some homeowners add hail guards to protect the condenser."],
 "marine": ["Many older homes use gas or oil furnaces, electric baseboards or wall heaters, and a large share have no central air.",
            "Ductless heat pumps are popular because they add cooling and efficient heating without new ductwork."],
 "coastal-mild": ["Wall and floor furnaces are still common in older bungalows, and many homes have no ductwork at all.",
                  "California's Title 24 energy code sets rules for replacements, including duct testing in many cases."],
}

SERVICE_POOL = {
 "hot-humid": ["ac-repair", "hvac-maintenance", "indoor-air-quality", "heat-pump-repair", "ac-installation", "air-duct-cleaning"],
 "hot-dry": ["ac-repair", "emergency-hvac-repair", "hvac-maintenance", "ac-installation", "air-duct-cleaning", "heat-pump-installation"],
 "warm-humid": ["ac-repair", "furnace-repair", "heat-pump-repair", "hvac-maintenance", "hvac-replacement", "thermostat-installation"],
 "cold": ["furnace-repair", "boiler-repair", "ac-repair", "mini-split-installation", "hvac-maintenance", "furnace-installation"],
 "mountain": ["furnace-repair", "ac-repair", "heat-pump-installation", "indoor-air-quality", "hvac-maintenance", "furnace-installation"],
 "marine": ["heat-pump-installation", "mini-split-installation", "furnace-repair", "indoor-air-quality", "hvac-maintenance", "heat-pump-repair"],
 "coastal-mild": ["mini-split-installation", "ac-installation", "heat-pump-installation", "furnace-repair", "indoor-air-quality", "hvac-maintenance"],
}

SVC_TEXT = {
 "ac-repair": ["Most {c} AC repair calls come down to a few parts: capacitors, contactors, fan motors, refrigerant leaks and clogged drains. A technician tests each one before replacing anything.",
               "When an air conditioner in {h1} or {h2} blows warm air, the cause is often a failed capacitor, a dirty coil or low refrigerant. A proper diagnosis keeps a small fix from turning into a new system.",
               "AC repair in {c} starts with checking airflow, electrical parts and refrigerant pressure. Ask for the diagnosis in writing before you approve a repair."],
 "emergency-hvac-repair": ["In {c}'s hottest weeks, a dead air conditioner can be dangerous for older adults, infants and pets. Tell us if anyone in the home is at risk so we can prioritize the request.",
                           "Urgent no-cooling calls spike in {c} during heat waves. While you wait, close blinds, run fans and move to the coolest room or a cooling center if needed.",
                           "If your system stops on a dangerously hot or cold day in {c}, mark the request as urgent and describe what happened just before it quit."],
 "hvac-maintenance": ["A {c} tune-up should include cleaning the coils, clearing the drain, checking refrigerant and electrical parts, and testing the thermostat. It's the best way to avoid peak-season breakdowns.",
                      "Seasonal maintenance in {c} catches worn capacitors, dirty coils and clogged drains before they fail. Book it before the busy season so you're not waiting when it matters.",
                      "Regular tune-ups help {c} systems last longer and run cheaper. Many homeowners in {h1} schedule one each spring and, with heat pumps, another in fall."],
 "indoor-air-quality": ["Indoor air quality work in {c} often means better filters, a dehumidifier or humidifier, sealed ducts and fresh-air ventilation. The right fix depends on what's bothering you.",
                        "For {c} homes, a MERV 11–13 filter (if the system can handle it), sealed ducts and humidity control solve many air quality complaints without expensive gadgets.",
                        "If your {c} home feels stuffy, smells musty or triggers allergies, an air quality check looks at filtration, humidity, ventilation and duct leaks."],
 "heat-pump-repair": ["Heat pump repairs in {c} often involve the reversing valve, defrost controls, refrigerant leaks or thermostat settings that call for backup heat too often.",
                      "A heat pump in {c} works in both seasons, so it wears faster than an AC alone. Ice that doesn't clear, weak airflow or high bills are signs to call.",
                      "When a {c} heat pump struggles, a technician checks refrigerant, the defrost board, outdoor coil and backup heat before recommending parts."],
 "ac-installation": ["A new AC in {c} should be sized with a Manual J load calculation, not by rule of thumb. Oversized systems short-cycle and leave homes clammy or uneven.",
                     "For AC installation in {c}, compare quotes on SEER2 rating, ductwork changes, permit, warranty and whether a load calculation was done.",
                     "Installing central air in an older {c} home may need new or resized ductwork. Ductless systems are another option when ducts aren't practical."],
 "air-duct-cleaning": ["Duct cleaning in {c} makes sense after renovations, pest problems or visible mold, but sealing leaky ducts usually saves more energy than cleaning them.",
                       "Leaky ducts in hot attics or crawlspaces waste a lot of energy in {c}. A duct test shows how much air is lost before it reaches your rooms.",
                       "If {c} rooms get uneven airflow or lots of dust, check the ducts for leaks, crushed runs and disconnected joints before paying for cleaning alone."],
 "heat-pump-installation": ["Heat pumps are a strong choice in {c} because one system heats and cools. Ask about inverter models and any {u} rebates before you buy.",
                            "Switching to a heat pump in {c} can replace both an old furnace and an old AC. The installer should check your electrical panel, ducts and winter design temperature.",
                            "For a new heat pump in {c}, look at SEER2 and HSPF2 ratings, cold-weather performance and available rebates from {u} or federal programs."],
 "furnace-repair": ["Furnace repairs in {c} usually involve igniters, flame sensors, pressure switches, inducer motors or blocked vents. A technician should also test for carbon monoxide.",
                    "If your {c} furnace runs but blows cold air or keeps shutting off, the cause is often a dirty flame sensor, a clogged filter or a blocked vent.",
                    "When the heat goes out in {c}, check the thermostat, filter and breaker first, then request service and describe any error codes or sounds."],
 "boiler-repair": ["Boiler repairs in {c} often involve circulator pumps, pressure problems, air in the lines or old controls. Steam systems also need clean sight glasses and working vents.",
                   "Older {c} homes with radiators depend on boilers that need yearly service. Banging pipes, cold radiators and pressure drops are signs to call.",
                   "A {c} boiler tune-up checks the burner, safety controls, expansion tank and pumps, and can extend the life of an older system."],
 "mini-split-installation": ["Ductless mini splits are a popular way to cool and heat older {c} homes without adding ductwork. Each indoor head serves a room or zone.",
                             "For {c} homes without ducts, a mini split adds efficient cooling and heating with only a small hole through the wall for the line set.",
                             "Mini splits work well in {c} additions, top floors and older homes. Ask the installer to plan head locations and condensate drainage carefully."],
 "furnace-installation": ["A new furnace in {c} should be sized for the home, not just matched to the old one. Ask about 90%+ AFUE models and whether a dual-fuel heat pump makes sense.",
                          "Replacing a furnace in {c} often includes new venting, a matched coil and a new thermostat. Get the permit and model numbers in your quote.",
                          "When choosing a new {c} furnace, compare AFUE efficiency, variable-speed blowers, warranty terms and any {u} rebates."],
 "hvac-replacement": ["Replacing a full HVAC system in {c} is a good time to fix ductwork, add a smart thermostat and size equipment correctly with a load calculation.",
                      "Many {c} homes are on their second or third system. When repair costs approach half the price of a new one, replacement often makes more sense.",
                      "For HVAC replacement in {c}, ask for a load calculation, a duct inspection and quotes for both a heat pump and a conventional system."],
 "hvac-repair": ["General HVAC repair in {c} covers anything from a blower that won't start to uneven rooms, strange noises or a system that won't switch modes. Describe the symptom and when it started.",
                 "When a {c} system acts up and you're not sure whether it's the heating or cooling side, an HVAC repair visit checks the controls, airflow, electrical parts and refrigerant together.",
                 "Many {c} HVAC repairs are electrical: surge-damaged control boards, failed capacitors and bad contactors. A surge protector on the outdoor unit can prevent repeat damage."],
 "thermostat-installation": ["A smart thermostat in {c} can manage heat pump backup heat, humidity and schedules. Some {u} programs offer rebates or bill credits.",
                             "Upgrading the thermostat is one of the cheapest HVAC improvements in {c}, especially for two-story homes or heat pumps with backup heat.",
                             "Thermostat installation in {c} should match your system type, including heat pump staging, dual fuel and any zoning dampers."],
}

SEASONS = {
 "hot-humid": [("Feb–Mar", "Book the cooling tune-up and clear the drain line before {c}'s long cooling season."),
               ("May–Sep", "Change filters every month, keep the outdoor unit clear and watch for water near the air handler."),
               ("Jun–Nov", "During hurricane season, have flooded or surge-hit equipment in {c} checked before restarting it."),
               ("Dec–Jan", "Test heat pump or furnace heat before cold fronts reach {c}.")],
 "hot-dry": [("Mar–Apr", "Book AC service and clean the condenser coil before {c} hits 100°F."),
             ("May–Sep", "Check filters monthly, shade the outdoor unit if you can, and keep the thermostat steady."),
             ("Jul–Sep", "After monsoon or dust storms in {c}, rinse the outdoor coil and check filters."),
             ("Nov–Dec", "Test the heating side and drain any evaporative cooler before frost.")],
 "warm-humid": [("Mar–Apr", "Cooling tune-up and drain cleaning before summer humidity reaches {c}."),
                ("Apr–Jun", "Rinse pollen and storm debris off the outdoor unit after severe weather."),
                ("Sep–Oct", "Heating tune-up for the furnace or heat pump before the first freeze in {c}."),
                ("Dec–Feb", "Watch for constant backup heat or ice on heat pumps during cold snaps.")],
 "cold": [("Sep–Oct", "Book furnace or boiler service before {c}'s heating season starts."),
          ("Nov–Mar", "Clear snow from furnace vents and outdoor units, and test carbon monoxide alarms."),
          ("Apr–May", "Schedule the AC check before {c}'s first humid stretch."),
          ("Jun–Aug", "Change filters monthly and keep the condenser clear of plants and debris.")],
 "mountain": [("Sep–Oct", "Furnace service before snow arrives in {c}, including a carbon monoxide check."),
              ("Nov–Mar", "Run a humidifier for dry air and clear snow from vents after storms."),
              ("Apr–May", "AC or heat pump tune-up before summer heat."),
              ("May–Aug", "After hailstorms in {c}, check the outdoor coil for bent fins.")],
 "marine": [("Sep–Oct", "Heating service before {c}'s rainy season."),
            ("Nov–Mar", "Watch for damp air and condensation; run bath and kitchen fans."),
            ("Apr–May", "Cooling check or heat pump service before summer heat waves."),
            ("Jul–Sep", "Upgrade filters during wildfire smoke and keep windows closed on smoky days.")],
 "coastal-mild": [("Apr–May", "Cooling tune-up before late-summer heat waves in inland {c}."),
                  ("Jul–Oct", "Upgrade filters during fire season and Santa Ana winds."),
                  ("Year-round", "Rinse salt deposits off outdoor units near the coast."),
                  ("Nov–Dec", "Heating check before the cool, rainy months.")],
}

MAINT_FAQ = {
 "hot-humid": "Book the cooling tune-up in late winter or early spring, before {c}'s long cooling season, and change filters monthly in summer. Heat pumps benefit from a second visit in fall.",
 "hot-dry": "Schedule AC service in March or April, before {c}'s triple-digit heat. Systems that run hard all summer also benefit from a fall check of the heating side.",
 "warm-humid": "Twice a year works best in {c}: a cooling check in spring and a heating check in fall. Heat pumps run in both seasons, so both visits matter.",
 "cold": "The most important visit in {c} is a heating check in early fall, before the first deep cold. Add an AC check in spring before humid weather.",
 "mountain": "Book furnace service in early fall, before {c}'s first snow, and an AC or heat pump check in spring. Ask for high-altitude combustion settings to be verified.",
 "marine": "Service the heating system in early fall, before {c}'s rainy season. Heat pumps should also get a spring check before summer heat waves.",
 "coastal-mild": "In {c}, a fall heating check and a spring cooling check work well. Coastal homes should also rinse salt off outdoor units every few months.",
}
HP_FAQ = {
 "hot-humid": "Yes. Heat pumps handle {c}'s short, mild winters easily and are already common here. Variable-speed models also remove more humidity in summer.",
 "hot-dry": "Yes. A heat pump covers {c}'s mild winters well, and modern models are rated for very high outdoor temperatures. Check the EER2 rating for peak-heat efficiency.",
 "warm-humid": "For most {c} homes, yes. Modern heat pumps heat well through typical winters, and a dual-fuel setup with a gas furnace covers rare deep freezes.",
 "cold": "Often, yes. Cold-climate heat pumps now heat well below freezing, and many {c} homes pair one with an existing furnace or boiler for the coldest days.",
 "mountain": "Yes, with the right model. Cold-climate heat pumps work at {c}'s winter temperatures, and pairing with a gas furnace is a common backup.",
 "marine": "Yes. {c}'s mild, damp winters are ideal for heat pumps, and the same system provides cooling during heat waves.",
 "coastal-mild": "Yes. {c}'s mild weather suits heat pumps well, and they can replace an old wall or floor furnace while adding cooling.",
}

IMG = {"hot-humid": ["house-with-palm-trees-humid-climate", "coastal-homes-with-palm-trees", "technician-inspecting-home-ac-unit"],
       "hot-dry": ["technician-testing-ac-coil-multimeter", "technician-checking-refrigerant-gauges", "rooftop-hvac-units-commercial-building"],
       "warm-humid": ["technician-inspecting-home-ac-unit", "heat-pump-beside-modern-home", "technician-checking-refrigerant-gauges"],
       "cold": ["snowy-neighborhood-street-winter", "hand-turning-radiator-valve", "suburban-house-in-winter-snow", "heating-system-service-hands"],
       "mountain": ["suburban-house-in-winter-snow", "heating-system-service-hands", "hand-adjusting-smart-thermostat"],
       "marine": ["heat-pump-outdoor-unit-on-wall", "mini-split-line-set-installation", "heat-pump-beside-modern-home"],
       "coastal-mild": ["mini-split-line-set-installation", "coastal-homes-with-palm-trees", "heat-pump-outdoor-unit-on-wall"]}
IMG_ALT = {"house-with-palm-trees-humid-climate": "Home with palm trees in hot, humid {c} weather",
           "coastal-homes-with-palm-trees": "Homes with palm trees in {c}, where air conditioners run most of the year",
           "technician-inspecting-home-ac-unit": "Technician inspecting a central air conditioner at a {c} home",
           "technician-testing-ac-coil-multimeter": "Technician testing an AC unit with a multimeter during a {c} service call",
           "technician-checking-refrigerant-gauges": "Technician checking refrigerant pressure on an outdoor unit in {c}",
           "rooftop-hvac-units-commercial-building": "Rooftop HVAC units on a building in {c}",
           "heat-pump-beside-modern-home": "Heat pump outdoor unit beside a home in {c}",
           "snowy-neighborhood-street-winter": "Snowy street in winter, when {c} furnaces and boilers work hardest",
           "hand-turning-radiator-valve": "Hand adjusting a radiator valve in an older {c} home",
           "suburban-house-in-winter-snow": "House in snow during a {c} winter",
           "heating-system-service-hands": "Technician servicing a heating system in {c}",
           "hand-adjusting-smart-thermostat": "Hand adjusting a smart thermostat in a {c} home",
           "heat-pump-outdoor-unit-on-wall": "Wall-mounted heat pump outdoor unit on a {c} home",
           "mini-split-line-set-installation": "Ductless mini split line set being installed in a {c} home"}

def pick(opts, slug, salt):
    return opts[h(f"{slug}:{salt}") % len(opts)]

def neighbors(slug, all_slugs, coords, k=3):
    near = sorted((miles(coords[slug], coords[o]), o) for o in all_slugs if o != slug)[:k]
    return near

def build_city(slug, d, nbrs, coords):
    c = d["name"]; short = d["short"]; ab = d["st"]; st = STATES[ab]
    kind = KIND[slug]; cen = CENSUS[(short if (short, ab) in CENSUS else c, ab)]
    state_name = st["name"]; state_path = f"/locations/{st['slug']}/"
    path = f"/locations/{st['slug']}/{slug.rsplit('-', 1)[0]}/"
    P = lambda opts, salt: pick(opts, slug, salt)
    hoods, subs = d["hoods"], d["suburbs"]
    u = util_short(d["util"])
    fill = lambda t: t.format(c=short, h1=hoods[0], h2=hoods[1], u=u)

    pop20 = int(cen["census2020"]); est = int(cen["est_latest"]); chg = float(cen["change_pct"]); area = float(cen["land_sqmi"]); dens = int(cen["density2020"])
    trend = "grown" if chg > 0.5 else "shrunk slightly" if chg < -0.5 else "held about steady"
    rank = int(cen["rank"])

    img = pick(IMG[kind], slug, 1)
    alt = IMG_ALT[img].format(c=short)

    # quick answer (40-60 words)
    qa = (f"{{{{BRAND}}}} arranges HVAC services in {c}, {ab}, including AC repair, furnace and heat pump service, installations and tune-ups. "
          f"We cover {fmt_list(hoods[:3])} and the rest of the city, plus nearby {subs[0]} and {subs[1]}. "
          + P([f"Send your ZIP code and the problem to book a local technician.", f"Tell us your {short} ZIP code and what the system is doing.", f"Share your ZIP code and a short description to get started."], 2))

    lead = P([f"Heating, cooling and air quality service for homes and businesses across {c}, from {hoods[0]} to {hoods[-1]}.",
              f"AC, heating and indoor air service in {c} and nearby {subs[0]}, {subs[1]} and {subs[2]}.",
              f"Local HVAC repair, replacement and maintenance for {c} homes and businesses in every neighborhood."], 3)

    # at a glance table
    rows = [
        (f"Population of {short} (2020 census)", f"{pop20:,}"),
        ("Latest Census Bureau estimate", f"{est:,} ({'+' if chg > 0 else ''}{chg:.1f}% since 2020)"),
        ("Land area", f"{area:,.1f} square miles"),
        ("Population density (2020)", f"{dens:,} people per square mile"),
        ("County", d["county"]),
        ("Climate type", KIND_LABEL[kind]),
        ("Federal AC efficiency region", STATE_REGION[ab]),
        ("Energy utilities", d["util"]),
    ]
    table = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows)
    size_line = P([f"{c} is the {ordinal(rank if rank < 22 else rank - 1)}-largest city in the United States by estimated population. It has {trend} since the 2020 census, which shapes how much of its housing is new and how much is decades old.",
                   f"With about {approx(est)} residents, {c} ranks {ordinal(rank if rank < 22 else rank - 1)} among U.S. cities. Its population has {trend} since 2020, and that pace affects how many homes are new builds versus older houses on aging systems.",
                   f"{c} spreads over {area:,.0f} square miles, with roughly {dens:,} people per square mile in 2020. That density, plus a population that has {trend} since 2020, shapes the mix of apartments, older homes and new construction."], 4)

    # climate + housing
    cx = CLIMATE_X[kind]
    climate_extra = " ".join([P(cx, 5)] + ([P([x for x in cx if x != P(cx, 5)], 6)] if h(slug) % 2 else []))
    hx = HOUSING_X[kind]
    housing_extra = P(hx, 7)

    # problems
    prow = "".join(f'<tr><td>{p}</td><td>{w}</td><td>{{{{LINK:/services/{s}/|{SVC[s]} in {short}}}}}</td></tr>' for p, w, s in d["problems"])

    # services detail
    pool = list(dict.fromkeys([s for _, _, s in d["problems"]] + SERVICE_POOL[kind]))[:6]
    svc_html = "".join(f"<h3>{SVC[s]} in {short}</h3><p>{fill(pick(SVC_TEXT[s], slug, 10 + i))} {{{{LINK:/services/{s}/|{P(['Read more about ', 'See our guide to ', 'Learn about '], 20 + i)}{nice(SVC[s])}}}}}.</p>" for i, s in enumerate(pool))

    # neighborhoods
    hood_pills = "".join(f"<li><span>{x}</span></li>" for x in hoods)
    hood_txt = P([f"Technicians cover all of {c}, including {fmt_list(hoods)}. We also take requests from nearby {fmt_list(subs)}.",
                  f"Our service area includes every {c} neighborhood, from {hoods[0]} and {hoods[1]} to {hoods[4]} and {hoods[5]}, plus the surrounding cities of {fmt_list(subs)}.",
                  f"Whether you live in {hoods[2]}, {hoods[3]} or anywhere else in {c}, send your ZIP code. Nearby {fmt_list(subs[:4])} are covered too."], 30)

    # utilities, rebates, permits
    util_html = (f"<p>{d['util']}</p>"
                 f"<p>{P([f'Before buying new equipment, check {u} for current rebates and the ', f'{u} and other local programs may offer rebates; search the ', f'Rebates change often, so ask {u} and search the '], 31)}"
                 f"<a href=\"https://www.dsireusa.org/\" rel=\"noopener\">DSIRE database</a> and the <a href=\"https://www.energystar.gov/rebate-finder\" rel=\"noopener\">ENERGY STAR rebate finder</a> for {short} programs.</p>"
                 f"<p>{P([f'Most equipment replacements in {short} need a mechanical permit from the city or county. Your contractor should pull it and arrange the inspection.', f'Expect a permit and inspection for most HVAC replacements in {c}. Ask who pulls the permit before you sign.', f'In {c}, a licensed contractor normally pulls the mechanical permit for a new furnace, AC or heat pump.'], 32)} "
                 f"For {state_name} licensing rules and how to check a contractor, see our {{{{LINK:{state_path}|guide to HVAC services in {state_name}}}}}.</p>")

    seas = "".join(f"<li><strong>{a}:</strong> {b.format(c=short)}</li>" for a, b in SEASONS[kind])

    # nearby cities
    nb_bits = []
    for i, (dist, o) in enumerate(nbrs):
        od = DATA[o]
        anchor = ["HVAC services in {n}", "{n} HVAC service", "heating and cooling in {n}", "HVAC help in {n}"][(i + h(slug)) % 4].format(n=od["short"])
        nb_bits.append(f"{{{{LINK:{CITY_PATH[o]}|{anchor}}}}} (about {round(dist / 5) * 5 if dist > 20 else round(dist)} miles away)")
    nb_html = P([f"<p>We also arrange {fmt_list(nb_bits)}. Each city guide covers its own climate, utilities and common problems.</p>",
                 f"<p>Other large cities near {short}: {fmt_list(nb_bits)}. See each guide for local details.</p>",
                 f"<p>Live between cities? Check {fmt_list(nb_bits)}.</p>"], 40)

    faqs = [
        (f"Do you provide HVAC service in all of {c}?", f"Yes. We take requests from every part of {c}, including {fmt_list(hoods[:4])}, and nearby {fmt_list(subs[:3])}."),
        (f"Which utility serves {c}?", d["util"]),
        (f"What HVAC problems are most common in {c}?", "; ".join(f"{p.lower()} ({w[0].lower() + w[1:]})" for p, w, _ in d["problems"]).capitalize() + "."),
        (f"When should I schedule HVAC maintenance in {c}?", MAINT_FAQ[kind].format(c=short)),
        (f"Is a heat pump a good choice in {c}?", HP_FAQ[kind].format(c=short)),
        (f"Do I need a permit to replace an HVAC system in {c}?", f"Usually, yes. Most HVAC replacements in {c} need a mechanical permit and inspection. A licensed contractor normally handles it; ask before work starts."),
        (f"How quickly can I get HVAC service in {short}?", P([f"It depends on the season and technician availability in {c}. Send your ZIP code and the problem, and we'll tell you the earliest time we can arrange.", f"Timing in {c} depends on demand: peak heat and cold snaps are busiest. Request service as soon as you notice a problem.", f"Availability changes with the weather in {c}. Booking maintenance before peak season avoids the longest waits."], 50)),
    ]
    faq_html = "".join(f'<details class="faq"><summary>{html.escape(q)}</summary>\n<div><p>{html.escape(a)}</p></div></details>\n' for q, a in faqs)

    wiki = WIKI.get(slug, f"{c.replace(' ', '_')},_{state_name.replace(' ', '_')}")
    eia_url = f"https://www.eia.gov/states/{ab}/analysis"
    census_src = "https://en.wikipedia.org/wiki/List_of_United_States_cities_by_population"

    body = f'''<div class="wrap page-head split">
<div>
<h1>HVAC Services in {c}, {ab}</h1>
<p class="lead">{lead}</p>
<div class="hero-cta">{{{{CALL_BUTTON}}}}</div>
</div>
<div>{{{{IMG:{img}|{alt}|eager}}}}</div>
</div>

<div class="wrap narrow">
<div class="answer"><p><strong>Quick answer:</strong> {qa}</p></div>

<h2>{c} at a glance</h2>
<p>{size_line}</p>
<div class="tbl"><table>
<thead><tr><th scope="col">{short} fact</th><th scope="col">Detail</th></tr></thead>
<tbody>{table}</tbody></table></div>

<h2>How {short}'s climate affects your HVAC system</h2>
<p>{d["climate"]} {climate_extra}</p>

<h2>Homes and HVAC systems in {short}</h2>
<p>{d["housing"]} {housing_extra}</p>

<h2>Common HVAC problems in {c}</h2>
<p>{d["local"]}</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Problem</th><th scope="col">Where it shows up</th><th scope="col">What helps</th></tr></thead>
<tbody>{prow}</tbody></table></div>

{{{{CTA:{P([f"Need heating or cooling help in {c}? Send your ZIP code and the problem.", f"AC or heat acting up in {short}? Request a local technician.", f"Get an HVAC technician to your {short} home."], 60)}}}}}
</div>

<section class="sec"><div class="wrap">
<h2>HVAC services in {c}</h2>
<p>Every service below is available across {c} and nearby {subs[0]}.</p>
{{{{SERVICES_GRID}}}}
</div></section>

<div class="wrap narrow">
<h2>What HVAC service looks like in {short}</h2>
{svc_html}

<h2>{short} neighborhoods and nearby cities we serve</h2>
<p>{hood_txt}</p>
<ul class="pills">{hood_pills}</ul>

<h2>Utilities, rebates and permits in {c}</h2>
{util_html}

<h2>Seasonal HVAC calendar for {short}</h2>
<ul>{seas}</ul>

<h2>HVAC services near {short}</h2>
{nb_html}

{{{{CTA:{P([f"Ready to book HVAC service in {c}? Request a technician.", f"Schedule heating, cooling or air quality service in {short}.", f"Tell us your {short} ZIP code to get started."], 61)}}}}}

<h2>HVAC questions for {c}</h2>
{faq_html}
<h2>Sources</h2>
<ul class="sources">
<li><a href="{census_src}" rel="noopener">U.S. Census Bureau figures for {c}, via Wikipedia's list of U.S. cities by population</a></li>
<li><a href="{eia_url}" rel="noopener">U.S. Energy Information Administration: {state_name} energy profile</a></li>
<li><a href="https://www.energy.gov/eere/buildings/appliance-and-equipment-standards-program" rel="noopener">DOE appliance and equipment standards</a></li>
<li><a href="https://www.dsireusa.org/" rel="noopener">DSIRE incentives database</a></li>
</ul>
<p class="note">Last reviewed {{{{UPDATED}}}}. Utility programs and local rules change; confirm with your utility and city. General information only (<a href="/editorial-policy/">editorial policy</a>).</p>
</div>
'''
    title = f"HVAC Services in {short}, {ab} | AC & Heating | ComfortRoute"
    if len(title) > 60: title = f"HVAC Services in {short}, {ab} | ComfortRoute"
    if len(title) > 60: title = f"HVAC Services {short}, {ab} | ComfortRoute"
    desc = f"HVAC services in {short}, {ab}: AC repair, furnace and heat pump service, installs and tune-ups in {hoods[0]}, {hoods[1]} and citywide. Local tips inside."
    if len(desc) > 155: desc = f"HVAC services in {short}, {ab}: AC repair, heating, heat pumps, installs and tune-ups in {hoods[0]} and citywide."
    if len(desc) > 155: desc = f"HVAC services in {short}, {ab}: AC repair, heating, installs and tune-ups citywide, plus local tips."
    return {"path": path, "title": title, "description": desc, "keyword": f"hvac services in {short.lower()}",
            "crumbs": [["Locations", "/locations/"], [state_name, state_path], [short, path]], "body": body, "src": "src/gen_cities.py",
            "location": {"name": f"{c}, {state_name}", "wiki": f"https://en.wikipedia.org/wiki/{wiki}", "type": "City"},
            "citations": [["U.S. cities by population (Census Bureau data)", census_src], [f"EIA: {state_name} energy profile", eia_url], ["DSIRE", "https://www.dsireusa.org/"]]}

def approx(n):
    return f"{n/1e6:.1f} million" if n >= 1e6 else f"{round(n, -3):,}"

def nice(name):
    t = name.lower()
    t = re.sub(r'\bhvac\b', 'HVAC', t)
    return re.sub(r'\bac\b', 'AC', t)

def ordinal(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"

STATE_REGION = {}
CITY_PATH = {}

def city_pages(states, services, state_regions, skip=()):
    SVC.update({s["slug"]: s["name"] for s in services})
    STATES.update({s["abbr"]: s for s in states})
    STATE_REGION.update(state_regions)
    coords = {}
    for slug, d in DATA.items():
        cen = CENSUS[(d["short"] if (d["short"], d["st"]) in CENSUS else d["name"], d["st"])]
        coords[slug] = (float(cen["lat"]), float(cen["lon"]))
        CITY_PATH[slug] = f"/locations/{STATES[d['st']]['slug']}/{slug.rsplit('-', 1)[0]}/"
    slugs = list(DATA)
    near = {s: neighbors(s, slugs, coords) for s in slugs}
    links = {s: {o: dist for dist, o in near[s]} for s in slugs}
    for s in slugs:                       # make links symmetric so every city gets 3+ inbound links
        for o, dist in list(links[s].items()):
            links[o].setdefault(s, dist)
    pages = []
    for s in sorted(slugs, key=lambda x: int(CENSUS[(DATA[x]["short"] if (DATA[x]["short"], DATA[x]["st"]) in CENSUS else DATA[x]["name"], DATA[x]["st"])]["rank"])):
        nb = sorted((dist, o) for o, dist in links[s].items())[:6]
        CITY_INDEX.setdefault(DATA[s]["st"], []).append((DATA[s]["short"], CITY_PATH[s]))
        if CITY_PATH[s] in skip:        # upgraded city: hand-written page in src/content/locations/
            continue
        pages.append(build_city(s, DATA[s], nb, coords))
    return pages
