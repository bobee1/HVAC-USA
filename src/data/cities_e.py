C = {}

C["omaha-ne"] = dict(name="Omaha", short="Omaha", st="NE", county="Douglas County",
 hoods=["Old Market","Dundee","Benson","Midtown","Millard","Elkhorn"], suburbs=["Council Bluffs","Bellevue","Papillion","La Vista","Gretna"],
 util="OPPD (Omaha Public Power District) supplies electricity, and Metropolitan Utilities District (MUD) supplies natural gas.",
 climate="Omaha has cold, windy winters with subzero nights and hot, humid summers. Its Missouri River location brings spring storms, hail and occasional flooding, as in 2019.",
 housing="Older neighborhoods like Dundee and Benson have early-1900s homes with boilers or older furnaces, while West Omaha suburbs like Millard and Elkhorn have newer homes with gas furnaces and central AC.",
 local="Furnace repair in deep cold, hail damage and humidity control in summer are the main needs. OPPD and MUD both offer rebates.",
 problems=[("Furnace failures in subzero cold","January","furnace-repair"),("Hail damage","Spring and summer storms","ac-repair"),("Older boilers","Dundee and Benson","boiler-repair")])

C["virginia-beach-va"] = dict(name="Virginia Beach", short="Virginia Beach", st="VA", county="Virginia Beach is an independent city",
 hoods=["Oceanfront","Kempsville","Great Neck","Princess Anne","Sandbridge","Red Mill"], suburbs=["Norfolk","Chesapeake","Hampton","Portsmouth","Suffolk"],
 util="Dominion Energy supplies electricity, and Virginia Natural Gas supplies natural gas.",
 climate="Virginia Beach has hot, humid summers and mild winters, with nor'easters and occasional hurricanes. Salt spray and sand near the oceanfront speed up corrosion of outdoor units.",
 housing="Many homes are from the 1970s–1990s with heat pumps, plus newer homes in the southern part of the city. Military families in Hampton Roads move often, so homes change owners frequently and maintenance histories are often unknown.",
 local="Salt-air corrosion, humidity, flooding in low areas and heat pump service are common needs.",
 problems=[("Salt-air corrosion","Oceanfront and Sandbridge","heat-pump-repair"),("Flooding in low areas","Storms and nor'easters","emergency-hvac-repair"),("Humidity and mold","Summer","indoor-air-quality")])

C["long-beach-ca"] = dict(name="Long Beach", short="Long Beach", st="CA", county="Los Angeles County",
 hoods=["Belmont Shore","Bixby Knolls","Naples","Downtown","Los Altos","North Long Beach"], suburbs=["Lakewood","Signal Hill","Carson","Seal Beach","Bellflower"],
 util="Southern California Edison supplies electricity, and the city's own Long Beach Utilities supplies natural gas.",
 climate="Long Beach has mild, sunny weather with ocean breezes. Coastal areas rarely need much cooling, but inland neighborhoods heat up during late-summer heat waves. Winters are cool but rarely cold.",
 housing="Craftsman homes, Spanish-style bungalows and older apartments often have wall heaters or small furnaces and no AC. The Port of Long Beach and nearby freeways add to outdoor air pollution.",
 local="Adding cooling, replacing wall heaters, salt-air corrosion near the beach and better filtration near the port are common projects.",
 problems=[("No cooling in older homes","Citywide","mini-split-installation"),("Old wall heaters","Bungalows and apartments","heat-pump-installation"),("Port and freeway pollution","Westside and North Long Beach","indoor-air-quality")])

C["oakland-ca"] = dict(name="Oakland", short="Oakland", st="CA", county="Alameda County",
 hoods=["Rockridge","Temescal","Fruitvale","Lake Merritt","Montclair","West Oakland"], suburbs=["Berkeley","Alameda","San Leandro","Emeryville","Piedmont"],
 util="PG&E delivers electricity and natural gas; Ava Community Energy is the default electricity supplier.",
 climate="Oakland has a mild climate: cool, foggy mornings near the bay and warmer, sunnier hills. Heat waves are rare but intense, and the 1991 Oakland Hills firestorm shows the fire risk in the hills.",
 housing="Oakland's Victorian homes, bungalows and older apartments often have gas floor furnaces or wall heaters and no central AC. Hill homes may have very limited access for equipment.",
 local="Replacing old gas furnaces, adding cooling and filtration, and working in tight hill homes are common needs. Title 24 applies to most replacements.",
 problems=[("Old floor and wall furnaces","Victorians and bungalows","heat-pump-installation"),("Wildfire smoke","Hills and fire season","indoor-air-quality"),("No cooling","Older homes","mini-split-installation")])

C["minneapolis-mn"] = dict(name="Minneapolis", short="Minneapolis", st="MN", county="Hennepin County",
 hoods=["Uptown","Northeast","North Loop","Longfellow","Linden Hills","Powderhorn"], suburbs=["St. Paul","Bloomington","Edina","Richfield","Brooklyn Park"],
 util="Xcel Energy supplies electricity, and CenterPoint Energy supplies natural gas.",
 climate="Minneapolis has some of the coldest winters of any large U.S. city, with long stretches below zero and heavy snow. Summers are warm and humid, with highs in the 80s.",
 housing="Many homes are early-1900s houses, duplexes and bungalows with gas furnaces or boilers in basements. Older homes often have little wall insulation, so heating equipment must work hard.",
 local="Furnace and boiler reliability is critical in subzero weather. Frozen intake vents on high-efficiency furnaces, humidifiers for dry winter air, and cold-climate heat pumps are common topics.",
 problems=[("Furnace failures in extreme cold","Winter","emergency-hvac-repair"),("Frozen furnace vents","After snowstorms","furnace-repair"),("Dry winter air","Citywide","indoor-air-quality")])

C["bakersfield-ca"] = dict(name="Bakersfield", short="Bakersfield", st="CA", county="Kern County",
 hoods=["Downtown","Westchester","Seven Oaks","Rosedale","East Bakersfield","Riverlakes"], suburbs=["Oildale","Shafter","Arvin","Lamont","Tehachapi"],
 util="PG&E supplies electricity and natural gas.",
 climate="Bakersfield is at the south end of the San Joaquin Valley, with long, hot, dry summers that often pass 100°F. Winters are cool, with tule fog. Dust and smoke often get trapped in the valley.",
 housing="Many homes are single-story stucco houses from the 1960s on, with gas furnaces and central AC, and newer homes on the west side. Attic ducts deal with extreme heat.",
 local="AC failures in heat waves, filtration for dust and smoke, and attic duct leaks are top concerns. Bakersfield is also an oil and farm town, so many businesses, shops and packing sheds run rooftop units and evaporative coolers that need regular service. Homes in Oildale and the older east side often have smaller ducts and window units, while Seven Oaks and Rosedale homes tend to have larger split systems, sometimes two per house.",
 problems=[("AC failures in long heat waves","Summer","ac-repair"),("Dust and smoke","Valley air","indoor-air-quality"),("Leaky attic ducts","Older homes","air-duct-cleaning")])

C["tulsa-ok"] = dict(name="Tulsa", short="Tulsa", st="OK", county="Tulsa County",
 hoods=["Brookside","Cherry Street","Maple Ridge","Brady Arts District","Midtown","Kendall-Whittier"], suburbs=["Broken Arrow","Owasso","Jenks","Bixby","Sand Springs"],
 util="Public Service Company of Oklahoma (PSO) supplies electricity, and Oklahoma Natural Gas supplies natural gas.",
 climate="Tulsa has hot, humid summers, cold winters with ice storms, and an active severe-weather season with hail and tornadoes. It's more humid than western Oklahoma.",
 housing="Maple Ridge and Midtown have historic homes from Tulsa's oil-boom era with boilers or older furnaces, while suburbs have newer homes with gas furnaces and central AC.",
 local="Humidity control, hail damage, ice-storm heating problems and older systems in historic homes are common calls.",
 problems=[("Hail damage","Spring storms","ac-repair"),("Older systems in historic homes","Maple Ridge and Midtown","hvac-replacement"),("Ice-storm heating problems","Winter","furnace-repair")])

C["tampa-fl"] = dict(name="Tampa", short="Tampa", st="FL", county="Hillsborough County",
 hoods=["Ybor City","Hyde Park","Seminole Heights","Westchase","South Tampa","New Tampa"], suburbs=["St. Petersburg","Clearwater","Brandon","Riverview","Wesley Chapel"],
 util="Tampa Electric (TECO) supplies electricity, and TECO Peoples Gas supplies natural gas.",
 climate="Tampa is hot and humid most of the year, with daily summer thunderstorms and very frequent lightning. Hurricanes Helene and Milton in 2024 brought storm surge and long outages to the region.",
 housing="Seminole Heights and Hyde Park have older bungalows with crawlspaces, while newer suburbs have concrete-block homes with heat pumps and attic air handlers. Flood zones are common near the bay.",
 local="Humidity, lightning damage, storm surge and flood damage to outdoor units, and mold control are the main concerns.",
 problems=[("Lightning and surge damage","Summer storms","hvac-repair"),("Flooded outdoor units","After hurricanes","emergency-hvac-repair"),("Mold and humidity","Year-round","indoor-air-quality")])

C["aurora-co"] = dict(name="Aurora", short="Aurora", st="CO", county="Arapahoe County (with parts in Adams and Douglas counties)",
 hoods=["Southlake","Saddle Rock","Del Mar Parkway","Tallyn's Reach","Fitzsimons area","Mission Viejo"], suburbs=["Denver","Centennial","Parker","Commerce City","Brighton"],
 util="Xcel Energy supplies electricity and natural gas to most of the city.",
 climate="Aurora is on the plains east of Denver at about 5,400 feet, with sunny, cold winters, hot summer days with cool nights, and frequent hail. Winds from the plains can be strong.",
 housing="Most homes date from the 1970s onward, many with gas furnaces and central AC, and fast-growing southeastern neighborhoods have newer builds. Older homes in northwest Aurora have aging systems.",
 local="Hail damage, altitude-adjusted furnace setup and dry indoor air are the most common HVAC needs.",
 problems=[("Hail-damaged condensers","Summer storms","ac-repair"),("Dry winter air","Citywide","indoor-air-quality"),("Aging furnaces","Older neighborhoods","furnace-installation")])

C["arlington-tx"] = dict(name="Arlington", short="Arlington", st="TX", county="Tarrant County",
 hoods=["Downtown Arlington","Entertainment District","Dalworthington Gardens area","Viridian","South Arlington","North Arlington"], suburbs=["Grand Prairie","Mansfield","Fort Worth","Dallas","Euless"],
 util="Oncor delivers electricity (retail providers sell it), and Atmos Energy supplies natural gas.",
 climate="Arlington sits between Dallas and Fort Worth and shares North Texas weather: summers near 100°F, hail-heavy springs and occasional ice storms.",
 housing="Arlington grew rapidly from the 1970s to the 1990s, so many homes have systems on their second or third replacement. Newer neighborhoods like Viridian have modern equipment.",
 local="Hail damage, aging systems in 1980s homes and summer AC failures are the most common calls.",
 problems=[("Hail-damaged condensers","Spring storms","ac-repair"),("Aging systems in 1980s homes","Much of the city","hvac-replacement"),("Summer AC failures","July and August","emergency-hvac-repair")])
