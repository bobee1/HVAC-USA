C = {}

C["jacksonville-fl"] = dict(name="Jacksonville", short="Jacksonville", st="FL", county="Duval County (the city and county are consolidated)",
 hoods=["Riverside","San Marco","Mandarin","Arlington","Southside","Jacksonville Beaches area"], suburbs=["Orange Park","Fernandina Beach","St. Augustine","Ponte Vedra Beach","Fleming Island"],
 util="JEA, the city-owned utility, supplies electricity; TECO Peoples Gas serves homes with natural gas.",
 climate="Jacksonville is hot and humid from May through September, with afternoon thunderstorms most summer days and highs near 90°F. Winters are mild but colder than South Florida, with a handful of frosty mornings each year. Hurricanes and tropical storms bring wind, storm surge along the St. Johns River and power outages, as Irma did in 2017.",
 housing="Jacksonville covers more land than any other city in the lower 48 states, so housing ranges from historic Riverside bungalows to new subdivisions on the Southside and near the beaches. Most homes are all-electric with heat pumps and air handlers in closets, garages or attics. Concrete-block homes from the 1950s–1970s often have aging ductwork.",
 local="Mold and humidity control, salt corrosion on outdoor units near the beaches, and heat pumps that run nearly all year are the main HVAC issues. Lightning-season surges also take out control boards and capacitors.",
 problems=[("High indoor humidity and musty smells","Older homes and closed-up houses","indoor-air-quality"),("Salt-air corrosion on condensers","Beaches and Intracoastal areas","heat-pump-repair"),("Surge-damaged boards and capacitors","Summer lightning season","hvac-repair")])

C["austin-tx"] = dict(name="Austin", short="Austin", st="TX", county="Travis County (with parts in Williamson and Hays counties)",
 hoods=["South Congress","East Austin","Hyde Park","Mueller","Circle C","North Austin"], suburbs=["Round Rock","Cedar Park","Pflugerville","Georgetown","San Marcos"],
 util="Austin Energy, the city-owned utility, supplies electricity, and Texas Gas Service supplies natural gas.",
 climate="Austin's summers are long and hot, with many days at or above 100°F, while winters are short and mostly mild. Ice storms are the exception: Winter Storm Uri in 2021 and the February 2023 ice storm both caused long outages. Hill Country cedar pollen in winter is a major allergy trigger.",
 housing="Central Austin has older bungalows and pier-and-beam homes with ducts in crawlspaces, while fast-growing suburbs have newer two-story homes with attic systems. The city's Energy Conservation Audit and Disclosure ordinance requires energy audits for many older homes when they sell.",
 local="AC breakdowns in long 100°F stretches, upstairs rooms that won't cool, and cedar-fever season filtration are common. Austin Energy offers rebates on efficient heat pumps and other upgrades.",
 problems=[("AC failing during 100°F stretches","Citywide summers","ac-repair"),("Cedar pollen and allergies","Winter months","indoor-air-quality"),("Hot upstairs rooms","Two-story suburban homes","hvac-repair")])

C["san-jose-ca"] = dict(name="San Jose", short="San Jose", st="CA", county="Santa Clara County",
 hoods=["Willow Glen","Downtown San Jose","Almaden Valley","Evergreen","Berryessa","Rose Garden"], suburbs=["Santa Clara","Sunnyvale","Milpitas","Campbell","Cupertino"],
 util="PG&E delivers electricity and natural gas; San José Clean Energy, the city's community choice program, buys most of the electricity residents use.",
 climate="San Jose has a mild Mediterranean climate, but it's warmer and drier than San Francisco. Summer days often reach the upper 80s and heat waves push past 100°F, while winters are cool and rainy with few freezes. Wildfire smoke drifts in from the hills in some fire seasons.",
 housing="Much of San Jose was built from the 1950s to the 1970s as ranch-style tract homes with gas furnaces and, in many cases, no central air. The city has adopted rules that favor all-electric new construction, and heat pumps are increasingly the standard replacement for furnace-and-AC pairs.",
 local="Adding air conditioning to older homes, switching from gas furnaces to heat pumps, and filtering wildfire smoke are the most common projects. California Title 24 rules and city permits apply to most replacements.",
 problems=[("No central air in older ranch homes","1950s–1970s neighborhoods","heat-pump-installation"),("Aging gas furnaces","Tract homes","furnace-installation"),("Wildfire smoke indoors","Fire season","indoor-air-quality")])

C["charlotte-nc"] = dict(name="Charlotte", short="Charlotte", st="NC", county="Mecklenburg County",
 hoods=["Uptown","South End","NoDa","Ballantyne","Dilworth","Plaza Midwood"], suburbs=["Concord","Gastonia","Huntersville","Matthews","Rock Hill"],
 util="Duke Energy Carolinas supplies electricity, and Piedmont Natural Gas supplies natural gas.",
 climate="Charlotte has hot, humid summers in the upper 80s and low 90s and cool winters with occasional ice storms. The humidity is the bigger challenge for comfort, and spring pollen from the region's pines and oaks coats outdoor units and filters.",
 housing="Charlotte has grown by more than 10% since 2020, so many homes are newer two-story builds with a heat pump upstairs and a gas furnace or heat pump downstairs. Older neighborhoods like Dilworth and Plaza Midwood have bungalows with crawlspace ducts that sweat in summer.",
 local="Humidity control, crawlspace moisture, heat pumps in ice storms and spring pollen-clogged coils are the main HVAC concerns. Duke Energy runs rebate programs for efficient equipment and thermostats.",
 problems=[("Sweating crawlspace ducts","Older bungalows","air-duct-cleaning"),("Pollen-clogged coils and filters","Spring","hvac-maintenance"),("Heat pumps in ice storms","Winter","heat-pump-repair")])

C["columbus-oh"] = dict(name="Columbus", short="Columbus", st="OH", county="Franklin County (with parts in Delaware and Fairfield counties)",
 hoods=["German Village","Short North","Clintonville","Victorian Village","Hilltop","Linden"], suburbs=["Dublin","Westerville","Hilliard","Grove City","Reynoldsburg"],
 util="AEP Ohio delivers electricity, and Columbia Gas of Ohio delivers natural gas; both allow customers to shop for supply.",
 climate="Columbus has four distinct seasons: cold, gray winters with snow and freezing rain, and warm, humid summers with highs in the 80s. Temperature swings in spring and fall can mean running heat in the morning and AC by afternoon.",
 housing="German Village brick cottages and Victorian Village homes often have older boilers or converted gravity furnaces, while suburbs like Dublin and Hilliard have newer gas furnaces with central AC. Intel's planned chip plant nearby and steady growth keep new construction busy.",
 local="Furnace tune-ups before winter, older systems in historic districts, and high-efficiency furnace vent problems in snow are frequent calls. Columbia Gas and AEP Ohio both offer efficiency rebates.",
 problems=[("Old boilers and gravity furnaces","German and Victorian Village","boiler-repair"),("Furnace no-heat calls","First cold snaps","furnace-repair"),("Spring and fall swings","Thermostat changeover seasons","thermostat-installation")])

C["indianapolis-in"] = dict(name="Indianapolis", short="Indianapolis", st="IN", county="Marion County (city and county government are unified)",
 hoods=["Broad Ripple","Fountain Square","Irvington","Meridian-Kessler","Mass Ave","Castleton"], suburbs=["Carmel","Fishers","Greenwood","Lawrence","Plainfield"],
 util="AES Indiana supplies electricity, and Citizens Energy Group supplies natural gas.",
 climate="Indianapolis has cold winters with periods below zero and hot, humid summers. Severe thunderstorms and the occasional tornado warning come with spring, and summer humidity makes air conditioning a necessity.",
 housing="Older neighborhoods like Irvington and Meridian-Kessler have early-1900s homes with boilers or furnaces that replaced coal systems, while suburbs to the north have large newer homes, often with two systems. Basements are common, so furnaces and water heaters usually sit below grade.",
 local="Furnace repairs in January, AC tune-ups before muggy summers, and balancing comfort in large two-story homes are the main calls.",
 problems=[("Furnace failures in deep cold","January and February","furnace-repair"),("Uneven temperatures in big homes","Northern suburbs","thermostat-installation"),("Aging systems in century-old homes","Irvington and Meridian-Kessler","hvac-replacement")])

C["san-francisco-ca"] = dict(name="San Francisco", short="San Francisco", st="CA", county="San Francisco County (city and county are consolidated)",
 hoods=["Mission District","Sunset","Richmond District","Noe Valley","SoMa","Pacific Heights"], suburbs=["Daly City","South San Francisco","Oakland","San Mateo","Sausalito"],
 util="PG&E delivers electricity and natural gas; CleanPowerSF supplies electricity to many households, and the SFPUC powers some city buildings.",
 climate="San Francisco has a cool, foggy summer and mild, damp winters. Most days stay in the 60s, so many homes never had air conditioning. Heat waves still happen, like the September 2022 event that pushed temperatures past 100°F, and the eastern neighborhoods warm up faster than the foggy Sunset and Richmond.",
 housing="Victorian and Edwardian flats, row houses and older apartment buildings make up much of the city, many heated by gas wall furnaces, floor furnaces or steam boilers. Ductless heat pumps are a popular way to add both efficient heating and occasional cooling without opening walls.",
 local="Replacing old wall and floor furnaces, adding cooling for rare heat waves, and moisture or mildew in foggy neighborhoods are common issues. San Francisco's building rules and Title 24 shape most projects.",
 problems=[("Old gas wall and floor furnaces","Victorian and Edwardian homes","heat-pump-installation"),("No cooling during heat waves","Citywide","mini-split-installation"),("Damp air and mildew","Foggy west side","indoor-air-quality")])

C["seattle-wa"] = dict(name="Seattle", short="Seattle", st="WA", county="King County",
 hoods=["Capitol Hill","Ballard","Fremont","West Seattle","Queen Anne","Beacon Hill"], suburbs=["Bellevue","Tacoma","Kent","Renton","Shoreline"],
 util="Seattle City Light, the city-owned utility, supplies electricity, and Puget Sound Energy supplies natural gas.",
 climate="Seattle's marine climate brings cool, wet winters and dry, mild summers. Freezes and snow are uncommon but disruptive. The June 2021 heat dome pushed temperatures to 108°F, a record that showed how few homes had air conditioning and drove a wave of heat pump installs.",
 housing="Craftsman homes, older bungalows and many apartments were built for heating only, often with oil furnaces, electric baseboards or gas furnaces. The city encourages oil-to-heat-pump conversions with incentives, and heat pumps have become a common replacement.",
 local="Converting oil furnaces and baseboard heat to heat pumps, adding cooling after record heat, and damp-air or mold control are the main projects. City Light offers heat pump rebates.",
 problems=[("Old oil furnaces","Older single-family homes","heat-pump-installation"),("No cooling during heat waves","Citywide","mini-split-installation"),("Damp air and mold","Long rainy season","indoor-air-quality")])

C["denver-co"] = dict(name="Denver", short="Denver", st="CO", county="Denver County (city and county are consolidated)",
 hoods=["Capitol Hill","Highlands","Cherry Creek","Park Hill","Washington Park","Stapleton (Central Park)"], suburbs=["Aurora","Lakewood","Arvada","Westminster","Englewood"],
 util="Xcel Energy supplies electricity and natural gas.",
 climate="Denver sits at 5,280 feet, so the air is thin and dry. Winters bring snow, cold snaps and chinook winds that can raise temperatures 30 degrees in hours, and summers are hot in the day but cool at night. Thin air and big daily swings affect how furnaces burn and how AC systems are sized.",
 housing="Denver's brick bungalows, Denver Squares and Victorians often have older boilers or gas furnaces, and many lacked central air until recently. Denver's climate rules and rebates from Xcel and the city encourage heat pumps when systems are replaced.",
 local="Altitude-adjusted furnace setup, adding cooling to older homes, dry indoor air in winter, and hail damage to outdoor units are common issues.",
 problems=[("Dry indoor air in winter","Citywide","indoor-air-quality"),("No AC in older bungalows","Highlands and Wash Park","heat-pump-installation"),("Hail-damaged condensers","Summer storms","ac-repair")])

C["nashville-tn"] = dict(name="Nashville", short="Nashville", st="TN", county="Davidson County (city and county government are combined)",
 hoods=["East Nashville","The Gulch","12 South","Germantown","Green Hills","Antioch"], suburbs=["Franklin","Brentwood","Murfreesboro","Hendersonville","Mount Juliet"],
 util="Nashville Electric Service (NES) supplies electricity from TVA, and Piedmont Natural Gas supplies natural gas.",
 climate="Nashville has hot, humid summers and cool winters with occasional ice and snow. Spring brings severe storms and tornadoes, including the March 2020 tornado that tore through East Nashville and Germantown. The May 2010 flood remains a reminder that outdoor equipment can be damaged by high water.",
 housing="Nashville is building fast, with tall, skinny homes replacing older houses in East Nashville and 12 South. Many homes use heat pumps, while older ones have gas furnaces and crawlspace ducts. Tall infill homes often need zoning or a second system for even temperatures.",
 local="Humidity control, heat pumps in winter cold snaps, storm-damaged equipment and uneven temperatures in tall infill homes are common calls.",
 problems=[("Uneven temperatures in tall infill homes","East Nashville and 12 South","thermostat-installation"),("Storm-damaged outdoor units","Spring severe weather","emergency-hvac-repair"),("Crawlspace duct moisture","Older homes","air-duct-cleaning")])
