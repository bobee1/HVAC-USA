S = {}

S["LA"] = dict(
 zones="2–3", region="Southeast",
 lic=("state", "Louisiana State Licensing Board for Contractors (mechanical work)", "Louisiana licenses mechanical and HVAC contractors through the State Licensing Board for Contractors, and many parishes require local permits."),
 cities=["New Orleans","Baton Rouge","Shreveport","Lafayette","Lake Charles","Kenner","Bossier City","Monroe","Alexandria","Houma","Metairie","Slidell"],
 climate="Louisiana is hot and humid for most of the year, with mild winters and occasional freezes. South Louisiana around New Orleans, Lafayette and Lake Charles has very high summer humidity, so air conditioners must remove large amounts of moisture. North Louisiana around Shreveport and Monroe gets slightly colder winters.",
 local="Hurricanes such as Ida in 2021 and Laura in 2020 caused long power outages and flooded outdoor equipment. Many homes are raised or on slabs in flood-prone areas, which affects where outdoor units should sit. High humidity feeds mold in ducts and air handlers, and salt air affects coastal parishes.",
 problems=[("Mold and musty ducts","Humid homes statewide","indoor-air-quality"),("Flooded or storm-damaged units","After hurricanes","emergency-hvac-repair"),("Clogged condensate drains","Long cooling seasons","hvac-maintenance"),("Undersized AC for humidity","Older homes in south Louisiana","ac-installation")])

S["ME"] = dict(
 zones="6–7", region="North",
 lic=("state", "Maine Oil and Solid Fuel Board and Propane and Natural Gas Board", "Maine licenses oil burner technicians and propane and natural gas technicians at the state level; electrical work for heat pumps needs a licensed electrician."),
 cities=["Portland","Lewiston","Bangor","South Portland","Auburn","Biddeford","Sanford","Saco","Westbrook","Augusta","Waterville","Brunswick"],
 climate="Maine has long, cold winters and short, mild summers. Inland and northern Maine regularly see subzero temperatures, while the coast around Portland is a little milder. Heating dominates energy use, though hotter summers have increased interest in cooling.",
 local="About two-thirds of Maine households use petroleum products, mainly heating oil, for heat, the largest share of any state, and most of the state lacks natural gas lines. That's why Maine has seen strong adoption of cold-climate heat pumps paired with existing oil boilers. Wood heat is also common in rural areas.",
 problems=[("Oil boiler no-heat calls","Older homes statewide","boiler-repair"),("Switching to cold-climate heat pumps","Homes cutting oil use","heat-pump-installation"),("Frozen pipes when heat fails","Deep winter cold","emergency-hvac-repair"),("Adding ductless cooling","Homes with radiators","mini-split-installation")])

S["MD"] = dict(
 zones="4–5", region="Southeast",
 lic=("state", "Maryland State Board of Heating, Ventilation, Air-Conditioning and Refrigeration Contractors (HVACR Board)", "Maryland licenses HVACR contractors and mechanics through the Maryland Department of Labor's HVACR Board."),
 cities=["Baltimore","Columbia","Germantown","Silver Spring","Waldorf","Frederick","Ellicott City","Glen Burnie","Gaithersburg","Rockville","Bethesda","Annapolis"],
 climate="Maryland has hot, humid summers and cold winters, with milder weather on the Eastern Shore and colder, snowier conditions in western Maryland's mountains. The Baltimore–Washington corridor needs strong cooling in summer and dependable heat in winter.",
 local="Older Baltimore rowhouses often have radiators and limited ductwork, while suburban homes in Montgomery and Howard counties commonly use heat pumps or gas furnaces with central air. Humid summers and Chesapeake Bay moisture make dehumidification important in basements.",
 problems=[("Rowhouses without ductwork","Baltimore city","mini-split-installation"),("Heat pump backup heat use","Western Maryland and cold snaps","heat-pump-repair"),("Damp basements","Humid summers statewide","indoor-air-quality"),("Aging boilers","Older city neighborhoods","boiler-repair")])

S["MA"] = dict(
 zones="5", region="North",
 lic=("state", "Massachusetts Division of Occupational Licensure (refrigeration technicians and gas fitters)", "Massachusetts licenses refrigeration technicians and contractors, gas fitters and sheet metal workers at the state level; cities issue permits."),
 cities=["Boston","Worcester","Springfield","Cambridge","Lowell","Brockton","Quincy","Lynn","New Bedford","Fall River","Newton","Somerville"],
 climate="Massachusetts has cold, snowy winters and warm summers that keep getting hotter. The Berkshires in the west get the most cold and snow. Cape Cod and the islands are milder, but windy and damp. Heat is the main job for most homes.",
 local="Many old homes in Boston, Worcester and Springfield have steam or hot-water boilers with radiators. About one in four homes here heat with oil. State programs push hard for heat pumps. Coast storms bring salt air and power cuts.",
 problems=[("Steam and hot-water boiler problems","Older homes and triple-deckers","boiler-repair"),("Oil-to-heat-pump conversions","Homes leaving heating oil","heat-pump-installation"),("No ducts for cooling","Older homes","mini-split-installation"),("Frozen pipes in outages","Winter storms","emergency-hvac-repair")])

S["MI"] = dict(
 zones="5–7", region="North",
 lic=("state", "Michigan Department of Licensing and Regulatory Affairs (LARA), Bureau of Construction Codes — mechanical contractor license", "Michigan licenses mechanical (HVAC) contractors through LARA's Bureau of Construction Codes."),
 cities=["Detroit","Grand Rapids","Warren","Sterling Heights","Ann Arbor","Lansing","Dearborn","Clinton Township","Livonia","Troy","Westland","Kalamazoo"],
 climate="Michigan has long, cold winters, especially in the Upper Peninsula and northern Lower Peninsula, where lake-effect snow piles up. Southern Michigan around Detroit and Ann Arbor has warm, humid summers. Furnaces carry the heaviest load, and almost 8 in 10 households heat with natural gas.",
 local="Lake-effect snow can bury outdoor units and vent pipes on high-efficiency furnaces, which can shut the furnace down. Older homes in Detroit and Grand Rapids may have boilers or very old furnaces. Rural areas off the gas grid often rely on propane.",
 problems=[("Snow-blocked furnace vents","Lake-effect snow areas","furnace-repair"),("Old boilers and furnaces","Older urban homes","hvac-replacement"),("Propane heating","Rural northern Michigan","furnace-repair"),("Humid summers","Southern Michigan","indoor-air-quality")])

S["MN"] = dict(
 zones="6–7", region="North",
 lic=("local", "Cities and counties, plus state licensing for gas and electrical work", "Minnesota does not issue a single statewide HVAC contractor license, but many cities license mechanical contractors, and gas and electrical work have state licensing requirements."),
 cities=["Minneapolis","Saint Paul","Rochester","Duluth","Bloomington","Brooklyn Park","Plymouth","Woodbury","Maple Grove","St. Cloud","Eagan","Eden Prairie"],
 climate="Minnesota has some of the coldest winters in the lower 48, with long stretches below zero in the north and around Duluth. Summers in the Twin Cities are warm and humid. Furnaces and boilers do the heavy lifting, and cold-climate heat pumps are growing quickly.",
 local="Two out of three Minnesota households heat with natural gas, and about one in eight use petroleum products, mainly propane, in rural areas. Deep cold stresses heat exchangers and igniters, and high-efficiency furnace vents can ice up. Very dry winter air makes humidifiers common.",
 problems=[("No heat in extreme cold","Statewide winter","emergency-hvac-repair"),("Frozen furnace vents and drains","High-efficiency furnaces","furnace-repair"),("Dry winter air","Heating season","indoor-air-quality"),("Propane furnaces","Rural Minnesota","furnace-repair")])

S["MS"] = dict(
 zones="2–3", region="Southeast",
 lic=("state", "Mississippi State Board of Contractors", "Mississippi licenses contractors, including mechanical and HVAC work above certain dollar thresholds, through the State Board of Contractors."),
 cities=["Jackson","Gulfport","Southaven","Biloxi","Hattiesburg","Olive Branch","Tupelo","Meridian","Greenville","Madison","Clinton","Pearl"],
 climate="Mississippi has long, hot, humid summers and mild winters with occasional hard freezes. The Gulf Coast around Gulfport and Biloxi is the most humid, while north Mississippi near Tupelo and Southaven gets colder winters and more ice.",
 local="About 1 in 10 Mississippi households use propane as their primary heat, double the national rate, mostly in rural areas. Hurricanes such as Katrina in 2005 still shape building practices on the coast, where salt air corrodes outdoor units. In the Delta and Pine Belt, many older homes have ductwork in vented crawlspaces that sweat in summer, and mobile and manufactured homes often use packaged units that need their own service routine.",
 problems=[("Humidity and mold","Statewide summers","indoor-air-quality"),("Coastal corrosion","Gulf Coast","ac-repair"),("Propane heating","Rural Mississippi","furnace-repair"),("Storm damage","Hurricane season","emergency-hvac-repair")])

S["MO"] = dict(
 zones="4–5", region="North",
 lic=("local", "Cities and counties (for example St. Louis and Kansas City)", "Missouri has no statewide HVAC contractor license; cities and counties such as St. Louis, Kansas City and Springfield license contractors and issue permits."),
 cities=["Kansas City","St. Louis","Springfield","Columbia","Independence","Lee's Summit","O'Fallon","St. Joseph","St. Charles","Blue Springs","Joplin","Jefferson City"],
 climate="Missouri has hot, humid summers and cold winters, with ice storms and rapid temperature swings. St. Louis and Kansas City both see summer heat indexes above 100°F and winter cold snaps well below freezing. The Ozarks in the south have slightly milder winters.",
 local="About half of Missouri households heat with natural gas and about 4 in 10 with electricity, and 95% have electric air conditioning. Older brick homes in St. Louis often have boilers or older furnaces, and tornado and hail season damages outdoor units.",
 problems=[("Hail and storm damage","Spring storm season","ac-repair"),("Old boilers","St. Louis brick homes","boiler-repair"),("Heat pump backup heat","Winter cold snaps","heat-pump-repair"),("Summer humidity","Statewide","indoor-air-quality")])

S["MT"] = dict(
 zones="5–6", region="North",
 lic=("local", "Cities, plus state licensing for plumbing, gas and electrical work", "Montana does not issue a statewide HVAC contractor license; contractor registration, gas fitting and electrical work have state requirements, and some cities issue permits."),
 cities=["Billings","Missoula","Great Falls","Bozeman","Butte","Helena","Kalispell","Belgrade","Havre","Anaconda","Miles City","Livingston"],
 climate="Montana has long, cold winters and short, warm summers. East of the Rockies, Arctic air can drop temperatures far below zero, while chinook winds can bring sudden thaws. Western valleys around Missoula and Kalispell are milder but get wildfire smoke in summer.",
 local="About half of Montana households heat with natural gas, about 3 in 10 with electricity, and about 6 in 100 with wood. Rural homes often rely on propane. Wildfire smoke has made filtration and air cleaners a summer priority.",
 problems=[("No heat in Arctic cold","Eastern Montana winters","emergency-hvac-repair"),("Wildfire smoke","Western valleys in summer","indoor-air-quality"),("Propane furnaces","Rural homes","furnace-repair"),("Adding cooling","Homes without AC","mini-split-installation")])
