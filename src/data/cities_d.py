C = {}

C["albuquerque-nm"] = dict(name="Albuquerque", short="Albuquerque", st="NM", county="Bernalillo County",
 hoods=["Nob Hill","Old Town","Northeast Heights","Downtown","Westside","North Valley"], suburbs=["Rio Rancho","Corrales","Los Lunas","Bernalillo","Tijeras"],
 util="PNM supplies electricity, and New Mexico Gas Company supplies natural gas.",
 climate="Albuquerque sits at about 5,300 feet in the high desert. Summers are hot and dry with highs in the 90s, while winters are cold at night with occasional snow. The dry air makes evaporative coolers effective, and spring winds bring dust.",
 housing="Many homes are single-story stucco or pueblo-revival houses with rooftop evaporative coolers and gas furnaces or wall heaters. Newer homes on the Westside and in the Heights are more likely to have refrigerated air.",
 local="Swamp cooler startup and shutdown, dry indoor air in winter, and altitude-adjusted furnace setup are the most common needs.",
 problems=[("Evaporative cooler service","Spring startup and fall shutdown","hvac-maintenance"),("Dry winter air","Citywide","indoor-air-quality"),("Wall heaters and older furnaces","Older homes","furnace-installation")])

C["fresno-ca"] = dict(name="Fresno", short="Fresno", st="CA", county="Fresno County",
 hoods=["Tower District","Fig Garden","Woodward Park","Sunnyside","Downtown","Bullard"], suburbs=["Clovis","Madera","Sanger","Selma","Kerman"],
 util="PG&E supplies electricity and natural gas.",
 climate="Fresno is in the San Joaquin Valley, with hot, dry summers that often exceed 100°F and cool, foggy winters. Tule fog can last for days in winter, and the valley traps smoke and pollution, giving Fresno some of the worst air quality in the country.",
 housing="Ranch-style homes from the postwar decades dominate, with gas furnaces and central AC or rooftop package units. Older homes have attic ductwork that leaks cooling into extreme summer heat.",
 local="AC failures in long 100°F stretches, filtering smoke and dust, and leaky attic ducts are top concerns. Title 24 rules apply to most replacements.",
 problems=[("AC failures in heat waves","Summer","ac-repair"),("Smoke and poor air quality","Fire season and stagnant winters","indoor-air-quality"),("Leaky attic ducts","Postwar homes","air-duct-cleaning")])

C["tucson-az"] = dict(name="Tucson", short="Tucson", st="AZ", county="Pima County",
 hoods=["Sam Hughes","Downtown","Catalina Foothills area","Midtown","Rita Ranch","Barrio Viejo"], suburbs=["Oro Valley","Marana","Sahuarita","South Tucson","Vail"],
 util="Tucson Electric Power (TEP) supplies electricity, and Southwest Gas supplies natural gas.",
 climate="Tucson sits higher than Phoenix, at about 2,400 feet, so summers are slightly milder but still regularly exceed 100°F. The summer monsoon brings humidity, dust storms and lightning, and winter nights can dip below freezing.",
 housing="Historic adobe homes in Barrio Viejo and older brick homes near the university often use evaporative coolers, while newer homes have heat pumps or gas furnaces with refrigerated air. Many homes have flat roofs with rooftop package units.",
 local="Switching between evaporative coolers and refrigerated air, monsoon surge damage, and rooftop unit wear are common needs.",
 problems=[("Monsoon surges and dust","July to September","hvac-repair"),("Evaporative coolers in humid weather","Monsoon season","ac-installation"),("Rooftop unit wear","Flat-roof homes","heat-pump-repair")])

C["sacramento-ca"] = dict(name="Sacramento", short="Sacramento", st="CA", county="Sacramento County",
 hoods=["Midtown","East Sacramento","Land Park","Natomas","Curtis Park","Pocket"], suburbs=["Elk Grove","Roseville","Folsom","Citrus Heights","West Sacramento"],
 util="SMUD (Sacramento Municipal Utility District) supplies electricity, and PG&E supplies natural gas.",
 climate="Sacramento has hot, dry summers with many 100°F days, but the evening Delta breeze often cools nights. Winters are cool, wet and foggy. Wildfire smoke from the Sierra foothills is a recurring summer problem.",
 housing="Older neighborhoods like East Sacramento and Land Park have 1920s–1940s homes with gas furnaces and added central AC, while Natomas and the suburbs have newer homes. SMUD heavily promotes switching from gas to all-electric heat pumps.",
 local="Heat pump conversions, AC repairs in heat waves, and smoke filtration are the main projects. SMUD rebates cover many electrification upgrades.",
 problems=[("Gas-to-heat-pump conversions","Older homes","heat-pump-installation"),("AC strain in 100°F heat","Summer","ac-repair"),("Wildfire smoke","Fire season","indoor-air-quality")])

C["atlanta-ga"] = dict(name="Atlanta", short="Atlanta", st="GA", county="Fulton County (with part in DeKalb County)",
 hoods=["Midtown","Buckhead","Virginia-Highland","Inman Park","West End","Grant Park"], suburbs=["Decatur","Sandy Springs","Marietta","Alpharetta","East Point"],
 util="Georgia Power supplies electricity; Atlanta Gas Light delivers natural gas, and customers buy it from a marketer they choose.",
 climate="Atlanta has hot, humid summers near 90°F and mild winters with occasional ice. Spring pollen from the region's pines is famous for coating cars and outdoor units yellow. Ice storms like the January 2014 event can paralyze the region.",
 housing="Atlanta's older neighborhoods have bungalows and Victorians with crawlspace ducts and gas furnaces, while suburbs have two-story homes with two systems. Heat pumps are common in newer homes.",
 local="Pollen-clogged coils and filters, crawlspace moisture, and upstairs comfort in two-story homes are the main issues.",
 problems=[("Pollen-clogged coils and filters","Spring","hvac-maintenance"),("Crawlspace moisture","Older bungalows","indoor-air-quality"),("Hot second floors","Two-story suburban homes","hvac-repair")])

C["kansas-city-mo"] = dict(name="Kansas City", short="Kansas City", st="MO", county="Jackson County (with parts in Clay, Platte and Cass counties)",
 hoods=["Crossroads","Westport","Brookside","Waldo","River Market","Northland"], suburbs=["Kansas City, KS","Overland Park","Independence","Lee's Summit","Olathe"],
 util="Evergy supplies electricity, and Spire supplies natural gas.",
 climate="Kansas City has hot, humid summers and cold winters with snow and ice. Spring brings severe storms and hail, and large temperature swings are common in every season.",
 housing="Brick homes and bungalows in Brookside and Waldo often have older gas furnaces or boilers, while the Northland and suburbs have newer homes with gas furnaces and central AC.",
 local="Hail damage, furnace repairs in cold snaps, and humidity control in summer are the main HVAC needs. Evergy and Spire offer rebates on efficient equipment.",
 problems=[("Hail-damaged condensers","Spring storms","ac-repair"),("Furnace repairs in cold snaps","Winter","furnace-repair"),("Older boilers","Brookside and Waldo","boiler-repair")])

C["mesa-az"] = dict(name="Mesa", short="Mesa", st="AZ", county="Maricopa County",
 hoods=["Downtown Mesa","Dobson Ranch","Las Sendas","Red Mountain","Eastmark","Superstition Springs"], suburbs=["Gilbert","Chandler","Tempe","Apache Junction","Queen Creek"],
 util="SRP supplies electricity to most of Mesa, with APS and the city's own utility serving some areas; natural gas comes from the City of Mesa or Southwest Gas depending on location.",
 climate="Mesa shares Phoenix's extreme heat, with summer highs past 110°F and very warm nights. Monsoon storms from July to September bring dust, wind and power surges. Winters are mild and sunny.",
 housing="Mesa has many single-story homes from the 1970s–1990s, plus newer master-planned communities in East Mesa like Eastmark. Winter visitors' homes and manufactured home communities often have packaged units or heat pumps that sit idle for months.",
 local="Summer breakdowns, dust-clogged coils, and systems that fail after sitting unused all summer in seasonal homes are common calls.",
 problems=[("AC breakdowns in extreme heat","Summer","emergency-hvac-repair"),("Seasonal homes with idle systems","Winter-visitor communities","hvac-maintenance"),("Dust-clogged coils","After monsoon storms","ac-repair")])

C["raleigh-nc"] = dict(name="Raleigh", short="Raleigh", st="NC", county="Wake County (with a small part in Durham County)",
 hoods=["Downtown","Five Points","North Hills","Oakwood","Brier Creek","Glenwood South"], suburbs=["Cary","Durham","Wake Forest","Apex","Garner"],
 util="Duke Energy Progress supplies electricity; natural gas comes from Enbridge Gas North Carolina (formerly PSNC Energy).",
 climate="Raleigh has hot, humid summers in the low 90s and mild winters with occasional ice. Hurricanes and tropical storms sometimes reach the area with heavy rain, and spring pine pollen is intense.",
 housing="Raleigh has grown more than 8% since 2020, with many new homes built with heat pumps. Older neighborhoods like Oakwood and Five Points have historic homes with crawlspace ducts and gas furnaces.",
 local="Humidity, crawlspace moisture, pollen-clogged equipment and heat pump service are the main concerns.",
 problems=[("Crawlspace moisture","Older neighborhoods","indoor-air-quality"),("Pollen-clogged equipment","Spring","hvac-maintenance"),("Heat pump tune-ups","New construction","heat-pump-repair")])

C["colorado-springs-co"] = dict(name="Colorado Springs", short="Colorado Springs", st="CO", county="El Paso County",
 hoods=["Old Colorado City","Broadmoor","Briargate","Downtown","Rockrimmon","Powers"], suburbs=["Fountain","Monument","Security-Widefield","Manitou Springs","Falcon"],
 util="Colorado Springs Utilities, the city-owned utility, supplies electricity, natural gas and water.",
 climate="Colorado Springs sits around 6,000 feet at the foot of Pikes Peak. Winters are cold and snowy but sunny, summers are warm with cool nights, and hailstorms are frequent. Wildfire smoke has affected the city in several recent summers.",
 housing="Many homes are from the 1970s onward with gas furnaces, and older homes often lack central air because nights stay cool. Rising summer heat is leading more homeowners to add AC or heat pumps.",
 local="Altitude-adjusted furnace setup, hail damage, dry indoor air and wildfire smoke are common concerns.",
 problems=[("Hail-damaged outdoor units","Summer storms","ac-repair"),("Dry winter air","Citywide","indoor-air-quality"),("Adding cooling","Older homes","ac-installation")])

C["miami-fl"] = dict(name="Miami", short="Miami", st="FL", county="Miami-Dade County",
 hoods=["Little Havana","Brickell","Coconut Grove","Wynwood","Little Haiti","Coral Way"], suburbs=["Hialeah","Miami Beach","Coral Gables","Doral","Kendall"],
 util="Florida Power & Light (FPL) supplies electricity; natural gas service is limited, so most homes are all-electric.",
 climate="Miami has a tropical climate: hot and humid most of the year, with a rainy season from May to October and nearly no winter. Hurricanes are the main hazard, and the salt air corrodes outdoor equipment.",
 housing="Miami has many high-rise condos with water-source heat pumps or chilled water, plus concrete-block homes with central AC or mini splits. Florida's building code requires outdoor units in hurricane zones to be anchored.",
 local="Mold and humidity control, salt-air corrosion, and storm preparation are central to HVAC work here. Condo units have unique systems that need specialized service.",
 problems=[("Mold and humidity","Year-round","indoor-air-quality"),("Salt-air corrosion","Coastal homes and condos","ac-repair"),("Hurricane-damaged units","Storm season","emergency-hvac-repair")])
