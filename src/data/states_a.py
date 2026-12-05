# Per-state data, part A. Facts are general/climatological; EIA heating facts live in research/eia-state-heating-*.txt
S = {}

S["AL"] = dict(
 zones="2–3", region="Southeast",
 lic=("state", "Alabama Board of Heating, Air Conditioning and Refrigeration Contractors", "Alabama licenses HVAC and refrigeration contractors at the state level, and many cities also require a business license and permits."),
 cities=["Birmingham","Huntsville","Montgomery","Mobile","Tuscaloosa","Hoover","Auburn","Dothan","Decatur","Madison","Florence","Gadsden"],
 climate="Alabama has long, humid summers and short, mostly mild winters. Gulf moisture keeps summer dew points high from Mobile to Montgomery, so air conditioners spend months removing water from the air as well as heat. Winters are cooler in the Tennessee Valley around Huntsville and Florence, where hard freezes are more common than on the coast. That north-south split decides how much backup heat a heat pump needs.",
 local="Along the Gulf Coast, salt air corrodes outdoor coils and cabinets, and hurricane season brings power outages and flooded condensers. Inland, frequent summer thunderstorms cause power surges that take out capacitors and control boards. Many homes are slab-on-grade with ducts in vented attics, where summer temperatures put extra load on duct insulation and sealing.",
 problems=[("Clogged condensate drains and attic overflow","Attic air handlers across the state","hvac-maintenance"),("Corroded outdoor coils","Mobile and Baldwin County coast","ac-repair"),("Surge-damaged capacitors and boards","Summer storm season statewide","ac-repair"),("Heat pumps short of heat in cold snaps","Huntsville and north Alabama","heat-pump-repair")])

S["AK"] = dict(
 zones="7–8", region="North",
 lic=("state", "Alaska Department of Labor (mechanical administrator licensing) and the state contractor registration program", "Alaska requires registered contractors and licensed mechanical administrators for many heating jobs. Check local rules in Anchorage and other cities too."),
 cities=["Anchorage","Fairbanks","Juneau","Wasilla","Sitka","Ketchikan","Kenai","Palmer","Kodiak","Bethel","Homer","Soldotna"],
 climate="Alaska spans climate zones 7 and 8, the coldest in the country. Southcentral Alaska around Anchorage has long, cold winters, while the Interior around Fairbanks regularly drops far below zero. The Southeast panhandle around Juneau and Ketchikan is milder but very wet. Cooling is rarely needed, but summer heat waves have become more common, and some homes are adding heat pumps that also provide cooling.",
 local="Heating equipment is mission-critical: a failed boiler or furnace in an Interior cold snap can freeze plumbing within hours. Many homes use oil-fired boilers or monitor-style heaters, and remote communities depend on fuel delivered by barge or air. Venting must handle extreme cold, so condensing equipment needs careful freeze protection for intake, exhaust and condensate lines.",
 problems=[("Frozen condensate and vent lines","Condensing furnaces and boilers in deep cold","furnace-repair"),("Oil burner soot and nozzle problems","Homes heated with fuel oil","boiler-repair"),("Circulator pump failures","Hydronic baseboard systems","boiler-repair"),("Moisture and condensation in tight homes","Energy-efficient new construction","indoor-air-quality")])

S["AZ"] = dict(
 zones="2–5", region="Southwest",
 lic=("state", "Arizona Registrar of Contractors (ROC)", "Arizona's Registrar of Contractors licenses HVAC contractors; you can search a license number on the ROC website."),
 cities=["Phoenix","Tucson","Mesa","Chandler","Gilbert","Glendale","Scottsdale","Peoria","Tempe","Surprise","Flagstaff","Yuma"],
 climate="Arizona is two climates in one state. The low desert around Phoenix, Tucson and Yuma has some of the longest, hottest cooling seasons in the country, with many summer days above 110°F; Phoenix logged 31 straight days at or above 110°F in July 2023. The high country around Flagstaff and Prescott has cold, snowy winters where heating matters more than cooling. Monsoon storms from July to September add humidity, dust and power surges.",
 local="In the desert, air conditioners run almost nonstop for months, so capacitors, contactors and condenser fan motors fail far more often than in milder states. Dust storms clog outdoor coils and filters, and rooftop units on low-slope roofs bake in direct sun. Older homes may still use evaporative (swamp) coolers, and many owners are converting to refrigerated air or heat pumps.",
 problems=[("Capacitor and contactor failures","Phoenix, Tucson and Yuma summers","ac-repair"),("Dust-clogged condenser coils","After haboobs and monsoon storms","hvac-maintenance"),("Leaky ducts in hot attics","Older valley homes","air-duct-cleaning"),("Furnace and heat pump faults in winter","Flagstaff, Prescott and the high country","furnace-repair")])

S["AR"] = dict(
 zones="3–4", region="Southeast",
 lic=("state", "Arkansas HVACR Licensing Board (Department of Labor and Licensing)", "Arkansas licenses HVACR contractors and technicians at the state level; cities also issue mechanical permits."),
 cities=["Little Rock","Fort Smith","Fayetteville","Springdale","Jonesboro","Rogers","Conway","North Little Rock","Bentonville","Pine Bluff","Hot Springs","Benton"],
 climate="Arkansas has hot, humid summers and winters that bring real cold, ice storms and the occasional snow, especially in the Ozarks of the northwest. The Delta in the east is flat and humid, while Northwest Arkansas around Fayetteville and Bentonville sits higher and cools off more at night. Most homes need both dependable air conditioning and dependable heat.",
 local="Ice storms can knock out power for days, so heat pump owners often want a backup heat source. Fast growth in Northwest Arkansas means many newer homes with modern equipment, while older homes in the Delta and central Arkansas often have aging systems and ductwork in crawlspaces that can collect moisture.",
 problems=[("Humidity and musty crawlspaces","Delta and central Arkansas","indoor-air-quality"),("Heat pump defrost and backup heat issues","Ozarks winters","heat-pump-repair"),("Storm-related electrical failures","Spring storm season","hvac-repair"),("Aging gas furnaces","Older homes statewide","furnace-repair")])

S["CA"] = dict(
 zones="2–6", region="Southwest",
 lic=("state", "Contractors State License Board (CSLB) — C-20 Warm-Air Heating, Ventilating and Air-Conditioning classification", "California's CSLB licenses HVAC contractors under the C-20 classification. Look up any license on the CSLB website before hiring."),
 cities=["Los Angeles","San Diego","San Jose","San Francisco","Fresno","Sacramento","Long Beach","Oakland","Bakersfield","Anaheim","Riverside","Stockton"],
 climate="California has more climate variety than any other state: mild marine weather on the coast, very hot summers in the Central Valley and inland deserts, and cold mountain winters in the Sierra Nevada. Coastal homes in San Francisco or San Diego may barely need air conditioning, while Fresno, Bakersfield, Riverside and Palm Springs run cooling for months. That's why the right system in one California city can be the wrong one 50 miles away.",
 local="California's building energy code, Title 24, sets strict rules for HVAC replacements, including duct testing in many cases, and heat pumps are increasingly favored. Wildfire smoke seasons have made better filtration a priority, and older homes in coastal cities often have floor furnaces or wall heaters and no ductwork at all, making ductless heat pumps a common upgrade.",
 problems=[("Wildfire smoke indoors","Fire-season air across the state","indoor-air-quality"),("AC failures in extreme heat","Central Valley and Inland Empire","ac-repair"),("Duct leakage found in testing","Older homes during replacements","air-duct-cleaning"),("No ductwork for cooling","Older coastal homes","mini-split-installation")])

S["CO"] = dict(
 zones="4–7", region="North",
 lic=("local", "Cities and counties (for example Denver, Colorado Springs and Aurora)", "Colorado has no single statewide HVAC contractor license; licensing is handled mainly by cities and counties, and gas work often needs a local license."),
 cities=["Denver","Colorado Springs","Aurora","Fort Collins","Lakewood","Thornton","Arvada","Westminster","Pueblo","Boulder","Greeley","Grand Junction"],
 climate="Colorado has sunny, dry weather with big temperature swings between day and night. The Front Range cities from Fort Collins to Pueblo get cold winters and hot, dry summers, while mountain towns face long, snowy heating seasons. Low humidity means homes often feel dry in winter, and high altitude changes how gas furnaces and burners must be set up.",
 local="High altitude affects combustion, so gas appliances need the right orifices and settings for elevation. Hailstorms along the Front Range regularly damage outdoor condenser fins. Many older Denver-area homes rely on boilers or older furnaces and had no air conditioning, and wildfire smoke has made filtration more important.",
 problems=[("Hail-damaged condenser coils","Front Range summers","ac-repair"),("Furnace combustion set-up at altitude","Mountain towns and the Front Range","furnace-repair"),("Very dry winter air","Statewide heating season","indoor-air-quality"),("Adding AC to older homes","Denver-area homes without ducts","mini-split-installation")])

S["CT"] = dict(
 zones="5", region="North",
 lic=("state", "Connecticut Department of Consumer Protection (heating, piping and cooling licenses)", "Connecticut licenses heating, piping and cooling contractors and journeypersons through the Department of Consumer Protection."),
 cities=["Bridgeport","Stamford","New Haven","Hartford","Waterbury","Norwalk","Danbury","New Britain","Greenwich","Bristol","Meriden","West Hartford"],
 climate="Connecticut has cold, snowy winters and warm, humid summers. Coastal towns along Long Island Sound are a little milder than the hills of Litchfield County and the northeast corner. Heating is the bigger job, but humid July and August days make central air conditioning or ductless systems a priority for many homeowners.",
 local="Older housing stock means many homes heat with oil-fired boilers and radiators or baseboard, with no ductwork for central air. That makes ductless mini splits and high-velocity systems popular for cooling. Nor'easters bring power outages, so reliable heating and backup plans matter.",
 problems=[("Oil boiler soot and no-heat calls","Older homes statewide","boiler-repair"),("No ducts for cooling","Colonials and older city homes","mini-split-installation"),("Converting from oil to heat pumps","Homeowners cutting fuel costs","heat-pump-installation"),("Frozen pipes when heat fails","Winter storms","emergency-hvac-repair")])

S["DE"] = dict(
 zones="4", region="Southeast",
 lic=("state", "Delaware Division of Professional Regulation (Board of Plumbing, Heating, Ventilation, Air Conditioning and Refrigeration Examiners)", "Delaware licenses HVACR contractors through the Division of Professional Regulation."),
 cities=["Wilmington","Dover","Newark","Middletown","Bear","Glasgow","Smyrna","Milford","Seaford","Georgetown","Lewes","Rehoboth Beach"],
 climate="Delaware has humid summers and moderately cold winters, with a long coastline on the Delaware Bay and the Atlantic. New Castle County in the north is a bit colder, while Sussex County's beach towns are milder but humid. Most homes need balanced heating and cooling, which makes heat pumps a natural fit.",
 local="Beach towns from Lewes to Fenwick Island see salt-air corrosion and many seasonal homes that sit empty for months, where humidity control matters. Hurricanes and nor'easters can flood outdoor units in low-lying areas.",
 problems=[("Salt-air coil corrosion","Sussex County beach towns","ac-repair"),("Humidity in seasonal homes","Vacation properties","indoor-air-quality"),("Heat pump backup heat use","Cold snaps in New Castle County","heat-pump-repair"),("Flooded outdoor units","Low-lying coastal areas","emergency-hvac-repair")])

S["DC"] = dict(
 zones="4", region="Southeast",
 lic=("state", "D.C. Department of Licensing and Consumer Protection (DLCP)", "Washington, D.C. licenses refrigeration and air-conditioning mechanics and requires permits through DLCP."),
 cities=["Capitol Hill","Georgetown","Navy Yard","Anacostia","Columbia Heights","Dupont Circle","Adams Morgan","Petworth","Brookland","Foggy Bottom","Shaw","Tenleytown"],
 climate="Washington, D.C. has hot, humid summers and cool winters with occasional snow. Summer heat waves combined with high humidity make reliable air conditioning essential, while winters are mild enough that heat pumps work well for most homes.",
 local="Historic rowhouses often have limited space for ductwork, older radiator systems, or units squeezed into closets and attics. That makes ductless mini splits and compact air handlers common upgrades. Condo and apartment buildings may need building approval for outdoor unit placement.",
 problems=[("Tight spaces for equipment","Historic rowhouses","mini-split-installation"),("Radiator and boiler issues","Older homes and apartments","boiler-repair"),("High humidity indoors","Summer statewide","indoor-air-quality"),("Undersized ductwork","Renovated rowhouses","hvac-repair")])
