C = {}

C["new-york-ny"] = dict(name="New York City", short="New York", st="NY", county="the five boroughs (New York, Kings, Queens, Bronx and Richmond counties)",
 hoods=["Manhattan","Brooklyn","Queens","The Bronx","Staten Island","Harlem"], suburbs=["Yonkers","New Rochelle","Mount Vernon","Hempstead","White Plains"],
 util="Con Edison supplies electricity across most of the city and gas in Manhattan, the Bronx and parts of Queens; National Grid supplies gas in Brooklyn, Staten Island and much of Queens.",
 climate="New York City has hot, sticky summers and cold, windy winters. Heat waves push apartments well into the 90s when window units can't keep up, and January nor'easters bring snow and long stretches near freezing. The urban heat island keeps Manhattan warmer at night than the suburbs.",
 housing="Most New Yorkers live in multifamily buildings, many heated by central steam or hot-water boilers that tenants don't control. Prewar walk-ups and brownstones rarely have ductwork, so window units, through-wall units and ductless mini splits are the common ways to cool. Building rules and the city's Local Law 97 emissions limits are pushing many buildings toward heat pumps.",
 local="Steam radiators that clank or overheat, window units that trip circuits in old wiring, and the challenge of placing outdoor condensers on roofs, terraces or fire-code-compliant spots are everyday HVAC issues here. Permits through the Department of Buildings and licensed trades are required for most installations.",
 problems=[("Noisy or overheating steam radiators","Prewar apartments and brownstones","boiler-repair"),("No ductwork for central air","Walk-ups and row houses","mini-split-installation"),("Overloaded circuits from window units","Older buildings","hvac-repair")])

C["los-angeles-ca"] = dict(name="Los Angeles", short="Los Angeles", st="CA", county="Los Angeles County",
 hoods=["San Fernando Valley","Hollywood","Downtown LA","Westside","South LA","Eastside"], suburbs=["Long Beach","Glendale","Santa Clarita","Pasadena","Torrance"],
 util="LADWP (Los Angeles Department of Water and Power) supplies electricity in the city; SoCalGas supplies natural gas.",
 climate="Los Angeles has mild, mostly dry weather near the coast and much hotter summers inland. The San Fernando Valley regularly tops 100°F in late summer, while beach neighborhoods stay in the 70s. Santa Ana winds in fall bring heat, very low humidity and wildfire smoke.",
 housing="Much of the housing stock is single-story ranch and bungalow homes from the 1920s to 1960s, many with wall or floor furnaces and no ductwork. Hillside homes have tight equipment access, and apartment buildings often rely on wall units. California's Title 24 rules apply to replacements, including duct testing in many cases.",
 local="Heat waves in the Valley overload old air conditioners, smoke from wildfires calls for better filtration, and older homes are adding ductless heat pumps for cooling. LADWP rebate programs and permits through the Department of Building and Safety shape most replacement projects.",
 problems=[("AC failures in Valley heat waves","San Fernando Valley","ac-repair"),("Old wall and floor furnaces","1920s–1950s homes","furnace-installation"),("Wildfire smoke indoors","Fire season citywide","indoor-air-quality")])

C["chicago-il"] = dict(name="Chicago", short="Chicago", st="IL", county="Cook County",
 hoods=["Lincoln Park","Logan Square","Hyde Park","Lakeview","Pilsen","Bridgeport"], suburbs=["Evanston","Oak Park","Cicero","Skokie","Naperville"],
 util="ComEd supplies electricity and Peoples Gas supplies natural gas in the city.",
 climate="Chicago has cold, windy winters and hot, humid summers. Wind off Lake Michigan cuts through in January, and the January 2019 polar vortex pushed temperatures near -23°F. Summer heat waves, like the deadly one in 1995, make reliable cooling a safety issue for older residents.",
 housing="Chicago is a city of brick bungalows, two-flats and greystones, many heated by boilers and radiators or older gravity furnaces. Adding central air to these homes often means high-velocity systems or ductless mini splits. Newer condos and suburban-style homes on the edges use gas furnaces with central AC.",
 local="Boiler service before winter, furnace failures in subzero cold, and damp basements in summer drive most calls. The city licenses HVAC contractors and requires permits for most equipment replacements.",
 problems=[("Boilers and radiators that won't heat evenly","Bungalows and two-flats","boiler-repair"),("Furnace failures in subzero cold","Citywide in January","furnace-repair"),("Adding cooling without ducts","Greystones and older homes","mini-split-installation")])

C["houston-tx"] = dict(name="Houston", short="Houston", st="TX", county="Harris County (with parts in Fort Bend and Montgomery counties)",
 hoods=["The Heights","Montrose","Midtown","Kingwood","Clear Lake","Alief"], suburbs=["Pasadena","Pearland","Sugar Land","The Woodlands","Katy"],
 util="CenterPoint Energy delivers electricity (you choose a retail electric provider) and supplies natural gas in much of the city.",
 climate="Houston is hot and humid for most of the year, with summer highs in the mid-90s and dew points that make it feel hotter. Winters are short and usually mild, but freezes like Winter Storm Uri in February 2021 can overwhelm heat pumps. Hurricanes such as Harvey in 2017 and Beryl in 2024 brought flooding and long power outages.",
 housing="Houston's sprawling single-family neighborhoods typically have air handlers in hot attics, where summer temperatures put enormous load on duct insulation and drain lines. Many homes from the 1970s and 1980s are on their second or third AC system, and newer homes in the suburbs often have two systems, one per floor.",
 local="Humidity is the defining HVAC issue here: oversized or poorly maintained systems leave homes clammy, and clogged condensate drains overflow into ceilings. After storms, flooded outdoor units and surge-damaged parts need inspection before restart.",
 problems=[("Clammy homes and mold","Citywide, especially older systems","indoor-air-quality"),("Attic drain pan overflows","Air handlers in attics","hvac-maintenance"),("Storm and flood damage","After hurricanes","emergency-hvac-repair")])

C["phoenix-az"] = dict(name="Phoenix", short="Phoenix", st="AZ", county="Maricopa County",
 hoods=["Arcadia","Ahwatukee","Maryvale","Downtown Phoenix","North Phoenix","Laveen"], suburbs=["Mesa","Glendale","Scottsdale","Tempe","Chandler"],
 util="APS (Arizona Public Service) and SRP (Salt River Project) supply electricity in different parts of the city; Southwest Gas supplies natural gas.",
 climate="Phoenix has one of the hottest climates of any large U.S. city. Summer highs routinely exceed 110°F, and the city logged 31 straight days at or above 110°F in July 2023. Nights stay hot, so air conditioners rarely get a break, and monsoon storms from July to September bring dust, humidity and power surges.",
 housing="Most homes are single-story stucco houses with rooftop package units or attic air handlers. Ductwork in superheated attics loses a lot of cooling, and many older homes still have evaporative coolers. New construction keeps spreading at the edges of the valley, while older central neighborhoods have aging systems.",
 local="Capacitors, contactors and condenser fan motors fail far more often here than in milder cities, and a dead AC in July is a health emergency. Dust storms clog coils, and SRP and APS both offer rebates for efficient replacements.",
 problems=[("AC breakdowns in extreme heat","Every summer, citywide","emergency-hvac-repair"),("Dust-clogged condenser coils","After haboobs and monsoons","hvac-maintenance"),("Hot attic ductwork","Single-story homes","air-duct-cleaning")])

C["philadelphia-pa"] = dict(name="Philadelphia", short="Philadelphia", st="PA", county="Philadelphia County (city and county are consolidated)",
 hoods=["Center City","South Philly","Fishtown","Northern Liberties","Manayunk","West Philadelphia"], suburbs=["Camden","Upper Darby","Norristown","Chester","Cherry Hill"],
 util="PECO supplies electricity, and Philadelphia Gas Works (PGW) supplies natural gas in the city.",
 climate="Philadelphia has humid summers in the upper 80s and 90s and cold winters with occasional snowstorms. Rowhouse blocks trap heat in summer, and older homes lose heat quickly in January cold.",
 housing="Philadelphia's rowhouses define its HVAC work: many still use gas boilers with radiators or older forced-air systems, and top-floor bedrooms overheat in summer. Narrow homes leave little room for ducts or outdoor units, so roof-mounted condensers and ductless systems are common.",
 local="Boiler and radiator service, rowhouse cooling and aging gas furnaces drive most calls. The city's Department of Licenses and Inspections handles permits, and contractors need city licensing.",
 problems=[("Hot top floors in rowhouses","South Philly and Fishtown","mini-split-installation"),("Aging boilers and radiators","Older rowhouses","boiler-repair"),("Roof-mounted condenser issues","Rowhouse roofs","ac-repair")])

C["san-antonio-tx"] = dict(name="San Antonio", short="San Antonio", st="TX", county="Bexar County",
 hoods=["Alamo Heights","Stone Oak","Southtown","Downtown","Medical Center","Westside"], suburbs=["New Braunfels","Schertz","Converse","Live Oak","Universal City"],
 util="CPS Energy, the city-owned utility, supplies both electricity and natural gas.",
 climate="San Antonio has long, hot summers with highs in the upper 90s and frequent 100°F days, plus mild winters with occasional hard freezes. Summers are a bit drier than Houston's, but humidity still climbs on Gulf breezes.",
 housing="The city's fast growth means many newer homes on the north side with modern systems, alongside older central neighborhoods with aging equipment and limestone or pier-and-beam homes with ducts in crawlspaces or attics.",
 local="AC failures in long heat waves, attic duct losses and heat pump performance in winter freezes are the main concerns. CPS Energy runs rebate programs for efficient HVAC equipment.",
 problems=[("AC failures in long heat waves","Citywide summers","ac-repair"),("Duct leaks in hot attics","Older and newer homes alike","air-duct-cleaning"),("Heat pumps in hard freezes","Winter cold snaps","heat-pump-repair")])

C["san-diego-ca"] = dict(name="San Diego", short="San Diego", st="CA", county="San Diego County",
 hoods=["La Jolla","North Park","Pacific Beach","Mira Mesa","Point Loma","Rancho Bernardo"], suburbs=["Chula Vista","Oceanside","Escondido","El Cajon","Carlsbad"],
 util="SDG&E (San Diego Gas & Electric) supplies electricity and natural gas.",
 climate="San Diego is famously mild near the coast, but inland neighborhoods heat up fast. Coastal areas may barely need air conditioning, while Mira Mesa, Rancho Bernardo and inland suburbs see summer and early-fall heat waves above 90°F. Santa Ana winds bring heat and dry air.",
 housing="Many coastal homes were built without central air and use wall heaters or small gas furnaces. As heat waves become more common, homeowners are adding ductless heat pumps or central AC, and Title 24 rules shape replacements.",
 local="Adding cooling to homes that never had it, keeping salt air off outdoor units near the coast, and filtration during fire season are the top HVAC needs.",
 problems=[("Homes with no cooling","Coastal and older homes","mini-split-installation"),("Salt-air corrosion","Beach neighborhoods","ac-repair"),("Inland heat waves","Mira Mesa and inland areas","ac-installation")])

C["dallas-tx"] = dict(name="Dallas", short="Dallas", st="TX", county="Dallas County (with parts in Collin, Denton, Kaufman and Rockwall counties)",
 hoods=["Uptown","Oak Lawn","Lakewood","Bishop Arts","Preston Hollow","Deep Ellum"], suburbs=["Irving","Garland","Plano","Mesquite","Richardson"],
 util="Oncor delivers electricity (you choose a retail provider), and Atmos Energy supplies natural gas.",
 climate="Dallas has long, hot summers with highs near 100°F and occasional ice storms in winter. The February 2021 winter storm brought days of subfreezing weather that tested heat pumps and furnaces across North Texas. Spring brings hail and severe storms.",
 housing="Ranch homes from the 1950s–1980s and newer two-story homes dominate, many with attic air handlers and gas furnaces paired with central AC. Two-story homes often have a second upstairs system that struggles in summer.",
 local="Hail-damaged condenser coils, overworked AC in July and August, and attic duct leaks are common. Upstairs comfort complaints are frequent in two-story homes.",
 problems=[("Hail-damaged outdoor units","Spring storm season","ac-repair"),("Upstairs rooms too hot","Two-story homes","hvac-repair"),("Freezes that stress heating","Winter storms","furnace-repair")])

C["fort-worth-tx"] = dict(name="Fort Worth", short="Fort Worth", st="TX", county="Tarrant County (with parts in Denton, Parker, Wise and Johnson counties)",
 hoods=["Downtown","Fairmount","TCU area","Alliance","Westover Hills","Stockyards"], suburbs=["Arlington","Keller","Haltom City","North Richland Hills","Burleson"],
 util="Oncor delivers electricity (retail providers sell it), and Atmos Energy supplies natural gas.",
 climate="Fort Worth shares North Texas weather: summers near 100°F, cold snaps and ice in winter, and hail-heavy springs. It has grown by more than 10% since 2020, one of the fastest gains among large U.S. cities.",
 housing="Fast growth in the north around Alliance means many new homes with modern equipment, while historic Fairmount and older neighborhoods have aging furnaces, pier-and-beam floors and ducts in crawlspaces or attics.",
 local="New-home warranty questions, hail damage and summer AC failures are the main calls, along with furnace service before winter.",
 problems=[("Hail-damaged condensers","Spring storms","ac-repair"),("Aging systems in historic homes","Fairmount and older areas","hvac-replacement"),("Builder-grade systems needing upgrades","New subdivisions","hvac-maintenance")])
