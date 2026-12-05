C = {}

C["oklahoma-city-ok"] = dict(name="Oklahoma City", short="Oklahoma City", st="OK", county="Oklahoma County (with parts in Canadian, Cleveland and Pottawatomie counties)",
 hoods=["Bricktown","Midtown","Paseo","Nichols Hills area","Capitol Hill","Deep Deuce"], suburbs=["Edmond","Moore","Norman","Midwest City","Yukon"],
 util="OG&E supplies electricity, and Oklahoma Natural Gas supplies natural gas.",
 climate="Oklahoma City has hot summers that often reach 100°F, cold, windy winters with ice storms, and one of the most active tornado seasons in the country. Wind, hail and big temperature swings put outdoor equipment through a lot. The February 2021 freeze brought days below zero.",
 housing="Oklahoma City covers more than 600 square miles, so it mixes older central neighborhoods with sprawling suburban subdivisions. Gas furnaces with central AC are the standard pairing, often with the furnace in a garage or attic.",
 local="Hail and wind damage to condensers, ice-storm heating failures, and dust and pollen from the plains are common. OG&E offers rebates and time-of-use plans that reward efficient cooling.",
 problems=[("Hail and wind damage","Spring storm season","ac-repair"),("Heating failures during ice storms","Winter","furnace-repair"),("Dust and pollen","Windy spring days","indoor-air-quality")])

C["el-paso-tx"] = dict(name="El Paso", short="El Paso", st="TX", county="El Paso County",
 hoods=["Kern Place","Sunset Heights","Northeast El Paso","Eastside","Westside","Upper Valley"], suburbs=["Socorro","Horizon City","Anthony","Las Cruces","Ciudad Juárez"],
 util="El Paso Electric supplies electricity, and Texas Gas Service supplies natural gas.",
 climate="El Paso sits in the Chihuahuan Desert at about 3,700 feet, with hot, dry summers near 100°F, cool nights and mild winters that still see freezes. The low humidity lets evaporative coolers work well, and spring winds carry dust across the city.",
 housing="Many El Paso homes are single-story brick, stucco or adobe-style houses with evaporative coolers on the roof, often paired with a gas furnace. Newer homes on the east and west sides typically have refrigerated air.",
 local="Swamp cooler service and seasonal startup, dust-clogged filters, and switching from evaporative to refrigerated air are the most common projects. Winter freezes can crack cooler water lines if they aren't drained.",
 problems=[("Evaporative cooler startup and pads","Late spring","hvac-maintenance"),("Dust storms clogging filters","Windy spring months","indoor-air-quality"),("Switching to refrigerated air","Older homes","ac-installation")])

C["las-vegas-nv"] = dict(name="Las Vegas", short="Las Vegas", st="NV", county="Clark County",
 hoods=["Summerlin","Downtown","Spring Valley","Centennial Hills","The Lakes","Desert Shores"], suburbs=["Henderson","North Las Vegas","Paradise","Boulder City","Enterprise"],
 util="NV Energy supplies electricity, and Southwest Gas supplies natural gas.",
 climate="Las Vegas has extremely hot, dry summers and mild winters. The city set an all-time record of 120°F in July 2024, and nights often stay above 90°F during heat waves. Winters are cool enough to run heat on most nights from December to February.",
 housing="Most homes were built since the 1980s, typically stucco with gas furnaces and air handlers in attics, plus some rooftop package units. Attics regularly pass 140°F in summer, which shortens the life of ducts and air handler parts.",
 local="Air conditioners run hard for months, so capacitors, contactors and fan motors fail often. Dust, hard-water scale and extreme attic heat add to the wear. NV Energy offers rebates and demand-response thermostat programs.",
 problems=[("AC failures in extreme heat","Every summer","emergency-hvac-repair"),("Failed capacitors and fan motors","Long cooling seasons","ac-repair"),("Hot attic ductwork","Two-story and single-story homes","air-duct-cleaning")])

C["boston-ma"] = dict(name="Boston", short="Boston", st="MA", county="Suffolk County",
 hoods=["Back Bay","South End","Dorchester","Jamaica Plain","Charlestown","East Boston"], suburbs=["Cambridge","Quincy","Somerville","Brookline","Newton"],
 util="Eversource supplies electricity, and National Grid supplies natural gas in most of the city; rebates come through Mass Save.",
 climate="Boston has cold, snowy winters with nor'easters and humid summers in the 80s. Ocean winds make winter feel colder near the harbor, and summer heat waves are short but sticky.",
 housing="Boston's row houses, brownstones and triple-deckers are often heated by gas or oil boilers with radiators, and many have no ductwork for central air. Ductless and cold-climate heat pumps are popular through the Mass Save program, and older buildings need careful placement for outdoor units.",
 local="Boiler and radiator service, oil-to-heat-pump conversions, and adding cooling to triple-deckers and brownstones are the main HVAC projects. Mass Save rebates and the state's building rules shape most upgrades.",
 problems=[("Old boilers and radiators","Triple-deckers and brownstones","boiler-repair"),("No ductwork for cooling","Older buildings","mini-split-installation"),("Oil heat conversions","Older homes","heat-pump-installation")])

C["detroit-mi"] = dict(name="Detroit", short="Detroit", st="MI", county="Wayne County",
 hoods=["Corktown","Midtown","Indian Village","Boston-Edison","Palmer Woods","Southwest Detroit"], suburbs=["Dearborn","Warren","Livonia","Southfield","Royal Oak"],
 util="DTE Energy supplies electricity and natural gas.",
 climate="Detroit has cold, snowy winters and warm, humid summers. Lake-influenced weather brings gray skies and long cold spells, while heavy summer rains like the 2021 floods have filled many basements, where furnaces and water heaters usually sit.",
 housing="Detroit's housing stock is old: brick homes and historic mansions in Indian Village and Boston-Edison often have boilers, and many bungalows have aging furnaces. Basements are nearly universal, which puts heating equipment at risk when sewers back up.",
 local="Furnace and boiler repairs, flood-damaged equipment in basements, and aging ductwork in older homes are the most common calls. DTE runs efficiency rebate programs.",
 problems=[("Flooded basement equipment","After heavy rains","emergency-hvac-repair"),("Aging boilers","Historic neighborhoods","boiler-repair"),("Old furnaces","Bungalows citywide","furnace-installation")])

C["louisville-ky"] = dict(name="Louisville", short="Louisville", st="KY", county="Jefferson County (city and county are merged)",
 hoods=["Highlands","Old Louisville","Germantown","St. Matthews","Crescent Hill","Shively"], suburbs=["Jeffersonville","New Albany","Shepherdsville","Jeffersontown","La Grange"],
 util="LG&E supplies electricity and natural gas.",
 climate="Louisville's Ohio River valley location makes summers hot and especially humid, with highs around 90°F. Winters are cool to cold with some snow and ice. Valley air can trap pollen and ozone on still summer days.",
 housing="Old Louisville has one of the largest collections of Victorian homes in the country, many with boilers or converted systems and very high ceilings. Shotgun houses in Germantown and the Highlands have narrow layouts that make duct runs tricky.",
 local="Humidity control, retrofitting systems in historic homes, and gas furnace service before winter are common needs.",
 problems=[("Muggy indoor air","River valley summers","indoor-air-quality"),("Heating large Victorian homes","Old Louisville","boiler-repair"),("Duct runs in shotgun houses","Germantown and the Highlands","mini-split-installation")])

C["portland-or"] = dict(name="Portland", short="Portland", st="OR", county="Multnomah County (with parts in Washington and Clackamas counties)",
 hoods=["Pearl District","Alberta Arts","Sellwood","Hawthorne","St. Johns","Laurelhurst"], suburbs=["Beaverton","Gresham","Hillsboro","Lake Oswego","Vancouver, WA"],
 util="Portland General Electric serves most of the city with electricity (Pacific Power serves some areas), NW Natural supplies gas, and Energy Trust of Oregon runs incentive programs.",
 climate="Portland has mild, wet winters and dry summers. Ice storms from Columbia Gorge winds can knock out power, and the June 2021 heat dome pushed the city to 116°F, far above anything most homes were built for.",
 housing="Craftsman and older bungalows dominate many neighborhoods, often with oil or gas furnaces and no air conditioning. Since the heat dome, heat pumps have become the default upgrade, and the city's Portland Clean Energy Fund has supported cooling for vulnerable households.",
 local="Heat pump conversions, oil tank decommissioning, adding cooling and filtering wildfire smoke are the main HVAC projects.",
 problems=[("No cooling during heat waves","Older homes","heat-pump-installation"),("Old oil furnaces","Craftsman neighborhoods","furnace-installation"),("Wildfire smoke","Late summer","indoor-air-quality")])

C["memphis-tn"] = dict(name="Memphis", short="Memphis", st="TN", county="Shelby County",
 hoods=["Midtown","Cooper-Young","Germantown area","Whitehaven","Downtown","East Memphis"], suburbs=["Bartlett","Germantown","Collierville","Southaven","West Memphis"],
 util="MLGW (Memphis Light, Gas and Water), the city-owned utility, supplies electricity, natural gas and water.",
 climate="Memphis has hot, very humid summers with highs in the 90s and mild winters with occasional ice storms. Its Mississippi River location brings heavy rain and severe spring storms.",
 housing="Midtown and Cooper-Young have older homes from the early 1900s, many with crawlspaces and older gas furnaces. Suburban homes to the east use gas furnaces or heat pumps with central AC.",
 local="Humidity, mold in crawlspaces, and AC systems working through long, muggy summers are the biggest issues. Ice storms can cause long outages and heating problems.",
 problems=[("Mold and moisture","Crawlspaces in older homes","indoor-air-quality"),("AC overworked in muggy heat","Long summers","ac-repair"),("Heating during ice storms","Winter","furnace-repair")])

C["baltimore-md"] = dict(name="Baltimore", short="Baltimore", st="MD", county="Baltimore is an independent city, not part of any county",
 hoods=["Fells Point","Canton","Federal Hill","Hampden","Roland Park","Mount Vernon"], suburbs=["Towson","Columbia","Dundalk","Catonsville","Glen Burnie"],
 util="BGE (Baltimore Gas and Electric) supplies electricity and natural gas.",
 climate="Baltimore has hot, humid summers and cool winters with periodic snow. The harbor and dense rowhouse blocks keep the city warmer than nearby suburbs, especially at night.",
 housing="Rowhouses define Baltimore: narrow brick homes with radiators, older gas furnaces or heat pumps, and condensers on roofs or in small backyards. Top floors overheat in summer, and old homes lose heat through leaky windows.",
 local="Rowhouse cooling, boiler and radiator repairs, and roof-mounted condenser problems are common. BGE and EmPOWER Maryland offer efficiency rebates.",
 problems=[("Hot upper floors","Rowhouses","mini-split-installation"),("Old radiator systems","Historic neighborhoods","boiler-repair"),("Roof-mounted units","Fells Point and Canton","ac-repair")])

C["milwaukee-wi"] = dict(name="Milwaukee", short="Milwaukee", st="WI", county="Milwaukee County",
 hoods=["Third Ward","Bay View","East Side","Riverwest","Walker's Point","Washington Heights"], suburbs=["Wauwatosa","West Allis","Waukesha","Greenfield","Shorewood"],
 util="We Energies supplies electricity and natural gas, and Focus on Energy runs statewide rebates.",
 climate="Milwaukee has long, cold winters with lake-effect snow and wind off Lake Michigan, plus warm summers that are often cooler near the lake. Subzero cold snaps are common in January.",
 housing="Milwaukee's housing includes many 'Polish flats' and duplexes, older bungalows and brick homes, often with gas furnaces or boilers in basements. Many older homes had cooling added later with window units.",
 local="Furnace failures in subzero weather, boiler service, and adding central or ductless cooling to duplexes are common calls.",
 problems=[("Furnace failures in deep cold","January","furnace-repair"),("Older boilers","Duplexes and older homes","boiler-repair"),("Adding AC to duplexes","Upper flats","mini-split-installation")])
