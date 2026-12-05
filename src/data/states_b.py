S = {}

S["FL"] = dict(
 zones="1–2", region="Southeast",
 lic=("state", "Florida Department of Business and Professional Regulation (DBPR), Construction Industry Licensing Board — Class A or B air-conditioning contractor", "Florida licenses air-conditioning contractors through DBPR; you can verify a license on the DBPR website."),
 cities=["Jacksonville","Miami","Tampa","Orlando","St. Petersburg","Hialeah","Port St. Lucie","Cape Coral","Tallahassee","Fort Lauderdale","Naples","Sarasota"],
 climate="Florida has the longest cooling season in the continental U.S. South Florida and the Keys sit in climate zone 1, where air conditioners run nearly year-round, and the rest of the state is zone 2 with brief, mild winters. Constant humidity means an air conditioner's ability to remove moisture matters as much as its cooling capacity. North Florida and the Panhandle get occasional freezes that test heat pumps and backup heat strips.",
 local="Hurricanes such as Ian in 2022 and Milton in 2024 show why outdoor units need secure tie-downs and why flooded equipment must be inspected before restarting. Salt air corrodes coils near the coast, and high humidity feeds mold in ducts and air handlers. Many condos have air handlers in closets with drain lines that clog and leak into units below.",
 problems=[("Clogged condensate drains and leaks","Condos and attic air handlers","hvac-maintenance"),("Salt-air coil corrosion","Coastal homes on both coasts","ac-repair"),("Mold and musty air","Humid homes and closed-up seasonal units","indoor-air-quality"),("Storm- and flood-damaged units","After hurricanes","emergency-hvac-repair")])

S["GA"] = dict(
 zones="2–4", region="Southeast",
 lic=("state", "Georgia State Construction Industry Licensing Board — Division of Conditioned Air Contractors", "Georgia licenses conditioned air contractors at the state level; check a license through the Georgia Secretary of State's licensing search."),
 cities=["Atlanta","Columbus","Augusta","Macon","Savannah","Athens","Sandy Springs","South Fulton","Roswell","Johns Creek","Warner Robins","Alpharetta"],
 climate="Georgia ranges from humid subtropical coast around Savannah to cooler mountain areas in the north. Metro Atlanta has hot, humid summers and winters with occasional ice storms. South Georgia's long summers and mild winters lean heavily on air conditioning, while north Georgia homes need dependable heat for cold snaps.",
 local="Ice storms in metro Atlanta can bring down power lines and stress heat pumps, and summer pop-up storms cause surges. Red clay dust and pollen load up filters and outdoor coils in spring. Many suburban homes have two systems, one for each floor, with the upstairs unit in a hot attic.",
 problems=[("Upstairs rooms too hot","Two-story homes in metro Atlanta","hvac-repair"),("Pollen-clogged filters and coils","Spring statewide","hvac-maintenance"),("Heat pump backup heat in ice storms","North Georgia winters","heat-pump-repair"),("High humidity","Coastal Georgia","indoor-air-quality")])

S["HI"] = dict(
 zones="1", region="Southeast",
 lic=("state", "Hawaii Contractors License Board (Department of Commerce and Consumer Affairs) — C-52 ventilating and air conditioning", "Hawaii licenses contractors through the Contractors License Board; verify licenses on the DCCA website."),
 cities=["Honolulu","East Honolulu","Pearl City","Hilo","Kailua","Waipahu","Kaneohe","Mililani","Kahului","Kihei","Ewa Beach","Kapolei"],
 climate="Hawaii's tropical climate is warm all year, cooled by trade winds. Heating is rarely needed: EIA reports about 44% of Hawaii households have no heating system at all. Cooling needs vary from breezy windward coasts to hotter, drier leeward areas like Kapolei, Ewa Beach and Kihei, where air conditioning runs much of the year.",
 local="Salt air is hard on outdoor units across the islands, so corrosion-resistant coils and regular rinsing matter. Electricity prices are among the highest in the country, so efficient inverter mini splits are a popular choice. Many homes were built without ductwork, making ductless systems the most common upgrade.",
 problems=[("Corroded outdoor units","Coastal homes on every island","ac-repair"),("High cooling bills","Leeward neighborhoods","mini-split-installation"),("Mold and humidity","Windward and shaded homes","indoor-air-quality"),("Clogged drains on wall units","Ductless heads running year-round","hvac-maintenance")])

S["ID"] = dict(
 zones="5–6", region="North",
 lic=("state", "Idaho Division of Occupational and Professional Licenses (HVAC Board)", "Idaho licenses HVAC contractors, journeymen and apprentices through the Division of Occupational and Professional Licenses."),
 cities=["Boise","Meridian","Nampa","Idaho Falls","Caldwell","Pocatello","Coeur d'Alene","Twin Falls","Post Falls","Lewiston","Eagle","Rexburg"],
 climate="Idaho has cold, snowy winters and hot, dry summers. The Treasure Valley around Boise and Nampa gets summer highs near 100°F, while eastern Idaho around Idaho Falls and Rexburg has long, cold winters. Low humidity means homes feel dry in winter and evaporative cooling can work in some areas.",
 local="Rapid growth in the Boise area means many newer homes with modern furnaces and AC, and growing interest in heat pumps. Winter temperature inversions in valleys can trap pollution, and summer wildfire smoke makes filtration a priority. In the Panhandle around Coeur d'Alene, snow loads and wet winters favor sturdy outdoor-unit stands, and the Snake River Plain's wind and dust clog coils faster than in town.",
 problems=[("Wildfire smoke","Summer statewide","indoor-air-quality"),("Furnace failures in cold snaps","Eastern Idaho winters","furnace-repair"),("AC strain in valley heat","Treasure Valley summers","ac-repair"),("Dry indoor air","Heating season","indoor-air-quality")])

S["IL"] = dict(
 zones="4–5", region="North",
 lic=("local", "Cities and counties (for example Chicago)", "Illinois has no single statewide HVAC contractor license; many cities, including Chicago, license HVAC contractors and require permits locally."),
 cities=["Chicago","Aurora","Joliet","Naperville","Rockford","Springfield","Elgin","Peoria","Champaign","Waukegan","Cicero","Bloomington"],
 climate="Illinois has cold winters and hot, humid summers. The Chicago area deals with lake-effect cold and wind off Lake Michigan, while southern Illinois is milder in winter and more humid in summer. The January 2019 polar vortex pushed temperatures in Chicago to around -23°F, a reminder of how hard furnaces can work here.",
 local="Chicago-area bungalows and two-flats often have older boilers or gravity furnaces, and adding central air means finding space for ducts. Suburban homes from the post-war boom are reaching the age where furnaces and AC need replacement together. Humid summers make dehumidification important in basements.",
 problems=[("Furnace failures in extreme cold","Chicago area and northern Illinois","furnace-repair"),("Old boilers and radiators","Chicago bungalows and two-flats","boiler-repair"),("Damp basements","Humid summers statewide","indoor-air-quality"),("Aging furnace + AC pairs","Post-war suburbs","hvac-replacement")])

S["IN"] = dict(
 zones="4–5", region="North",
 lic=("local", "Cities and counties (for example Indianapolis)", "Indiana does not issue a statewide HVAC contractor license; licensing and permits are handled by cities and counties such as Indianapolis."),
 cities=["Indianapolis","Fort Wayne","Evansville","South Bend","Carmel","Fishers","Bloomington","Hammond","Gary","Lafayette","Muncie","Noblesville"],
 climate="Indiana has cold winters, warm and humid summers, and frequent swings between the two in spring and fall. Northern Indiana near Lake Michigan sees lake-effect snow, while southern Indiana around Evansville is milder in winter and more humid in summer. Both a reliable furnace or heat pump and a good air conditioner are needed.",
 local="Rural Indiana homes beyond gas lines often heat with propane, and EIA reports about 7 in 100 Indiana homes use petroleum products, mainly propane. Spring storms and tornado season bring power outages and surge damage.",
 problems=[("Propane furnace service","Rural homes off the gas grid","furnace-repair"),("Storm and surge damage","Spring storm season","hvac-repair"),("Humid summers","Southern Indiana","indoor-air-quality"),("Heat pump efficiency in cold","Northern Indiana winters","heat-pump-installation")])

S["IA"] = dict(
 zones="5–6", region="North",
 lic=("state", "Iowa Plumbing and Mechanical Systems Board", "Iowa licenses HVAC, refrigeration and hydronic professionals through the Plumbing and Mechanical Systems Board."),
 cities=["Des Moines","Cedar Rapids","Davenport","Sioux City","Iowa City","West Des Moines","Ankeny","Waterloo","Ames","Council Bluffs","Dubuque","Urbandale"],
 climate="Iowa has cold, windy winters and hot, humid summers. Northern Iowa is colder and snowier, while southern Iowa is slightly milder. Strong winds increase heat loss in winter, and humid summers make air conditioning important across the state.",
 local="About one in eight Iowa households heat with propane, almost triple the national rate, so propane furnaces and tank delivery planning are common in rural areas. Derecho windstorms, like the August 2020 storm across eastern Iowa, can damage outdoor units and knock out power for days.",
 problems=[("Propane furnace issues","Rural homes","furnace-repair"),("Storm-damaged outdoor units","After severe wind events","emergency-hvac-repair"),("Furnace failures in deep cold","Northern Iowa","furnace-repair"),("Humidity control","Summer statewide","indoor-air-quality")])

S["KS"] = dict(
 zones="4–5", region="North",
 lic=("local", "Cities and counties (for example Wichita and Johnson County)", "Kansas has no statewide HVAC contractor license; cities and counties such as Wichita and Johnson County license contractors and issue permits."),
 cities=["Wichita","Overland Park","Kansas City","Olathe","Topeka","Lawrence","Shawnee","Lenexa","Manhattan","Salina","Hutchinson","Leavenworth"],
 climate="Kansas has hot summers, cold winters and fast weather changes. Western Kansas is drier with bigger temperature swings, while eastern Kansas around Kansas City and Lawrence is more humid. Strong winds and severe storms are common in spring and early summer.",
 local="Hail and tornadoes damage outdoor condensers, and dust from dry spells clogs coils in western Kansas. Many homes in the Kansas City suburbs have systems from the same era that are now due for replacement.",
 problems=[("Hail-damaged condensers","Spring storm season","ac-repair"),("Dusty coils and filters","Western Kansas","hvac-maintenance"),("Aging furnace + AC systems","Kansas City suburbs","hvac-replacement"),("Furnace failures in cold snaps","Statewide winter","furnace-repair")])

S["KY"] = dict(
 zones="4", region="Southeast",
 lic=("state", "Kentucky Department of Housing, Buildings and Construction — HVAC licensing", "Kentucky licenses master HVAC contractors and journeymen at the state level."),
 cities=["Louisville","Lexington","Bowling Green","Owensboro","Covington","Georgetown","Richmond","Florence","Elizabethtown","Hopkinsville","Nicholasville","Frankfort"],
 climate="Kentucky sits in a mixed, humid climate with hot summers and cold winters. Louisville and the Ohio River valley are humid, while eastern Kentucky's mountains are cooler with more snow. Both heating and cooling matter, and heat pumps are common.",
 local="More than half of Kentucky households use electricity as their primary heating source, so heat pumps and backup heat strips are everyday equipment. Ice storms, like the 2009 storm across western Kentucky, can cut power for days. Older homes in eastern Kentucky may rely on propane or wood.",
 problems=[("Heat pump backup heat running constantly","Cold snaps statewide","heat-pump-repair"),("Humid summers","Ohio River valley","indoor-air-quality"),("Power loss in ice storms","Western Kentucky","emergency-hvac-repair"),("Propane furnaces","Eastern Kentucky","furnace-repair")])
