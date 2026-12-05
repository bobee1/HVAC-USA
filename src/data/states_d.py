S = {}

S["NE"] = dict(
 zones="5", region="North",
 lic=("local", "Cities (for example Omaha and Lincoln)", "Nebraska has no statewide HVAC contractor license; cities such as Omaha and Lincoln license mechanical contractors and issue permits, and contractors register with the state."),
 cities=["Omaha","Lincoln","Bellevue","Grand Island","Kearney","Fremont","Hastings","Norfolk","Columbus","North Platte","Papillion","La Vista"],
 climate="Nebraska has cold, windy winters and hot summers, with big temperature swings and severe spring storms. Eastern Nebraska around Omaha and Lincoln is more humid, while the western Panhandle is drier with colder nights.",
 local="About 6 in 10 Nebraska households heat with natural gas, 3 in 10 with electricity and about 8 in 100 with propane, mostly in rural areas. Hail and high winds regularly damage outdoor condensers, and insurance claims for hail-dented coils are common after spring storms. Many farmhouses and acreages outside Omaha and Lincoln run propane furnaces with long duct runs, while newer subdivisions in Papillion and Bellevue lean on gas furnaces paired with central air.",
 problems=[("Hail-damaged condensers","Spring and summer storms","ac-repair"),("Propane furnaces","Rural Nebraska","furnace-repair"),("Furnace failures in wind-driven cold","Statewide winter","furnace-repair"),("Dry winter air","Heating season","indoor-air-quality")])

S["NV"] = dict(
 zones="3–5", region="Southwest",
 lic=("state", "Nevada State Contractors Board (C-21 refrigeration and air conditioning)", "Nevada licenses HVAC contractors through the State Contractors Board; check a license on the board's website."),
 cities=["Las Vegas","Henderson","Reno","North Las Vegas","Sparks","Carson City","Fernley","Elko","Mesquite","Boulder City","Pahrump","Spring Creek"],
 climate="Nevada spans extreme desert heat in the south and cold, high-desert winters in the north. Las Vegas and Henderson routinely top 110°F in summer, while Reno, Carson City and Elko get freezing winters and snow. Humidity is low statewide.",
 local="In southern Nevada, air conditioners run hard for months, and attic temperatures soar, so capacitors, fan motors and duct insulation fail often. Over three in five Nevada households heat with natural gas. Northern Nevada homes need dependable furnaces and see wildfire smoke in summer.",
 problems=[("AC failures in extreme heat","Las Vegas valley","ac-repair"),("Hot attic ducts","Southern Nevada homes","air-duct-cleaning"),("Furnace service before winter","Reno and northern Nevada","furnace-repair"),("Dust-clogged coils","Desert areas","hvac-maintenance")])

S["NH"] = dict(
 zones="5–6", region="North",
 lic=("local", "Towns and cities, plus state licensing for gas fitters and electricians", "New Hampshire does not issue a statewide HVAC contractor license; gas fitters and electricians are licensed by the state, and towns issue permits."),
 cities=["Manchester","Nashua","Concord","Derry","Dover","Rochester","Salem","Merrimack","Hudson","Londonderry","Keene","Portsmouth"],
 climate="New Hampshire has cold, snowy winters, especially in the White Mountains and north country, and mild summers. The southern tier around Nashua and Manchester is a little warmer. Heating is the main energy use in most homes.",
 local="Almost three-fifths of New Hampshire households heat with petroleum products, and two-fifths use fuel oil, more than 10 times the national average. About one in five use propane, and about 5% heat with wood. Many homeowners are adding cold-climate heat pumps to reduce oil use.",
 problems=[("Oil boiler and furnace service","Homes statewide","boiler-repair"),("Adding cold-climate heat pumps","Homes cutting oil use","heat-pump-installation"),("Frozen pipes in outages","Winter storms","emergency-hvac-repair"),("No ducts for cooling","Older homes","mini-split-installation")])

S["NJ"] = dict(
 zones="4–5", region="North",
 lic=("state", "New Jersey State Board of Examiners of Master HVACR Contractors", "New Jersey licenses master HVACR contractors at the state level; towns issue permits and inspections."),
 cities=["Newark","Jersey City","Paterson","Elizabeth","Lakewood","Edison","Woodbridge","Toms River","Hamilton","Trenton","Clifton","Camden"],
 climate="New Jersey has hot, humid summers and cold winters, milder along the shore and in the south, and colder and snowier in the northwest hills. Seven in ten households heat with natural gas, and air conditioning is essential in humid summers.",
 local="Older homes in North Jersey cities often have steam or hot-water boilers. Shore towns face salt air and flooding; Superstorm Sandy in 2012 flooded many basement furnaces and outdoor units. Dense neighborhoods can make outdoor unit placement and noise a concern.",
 problems=[("Old steam and hot-water boilers","Older North Jersey homes","boiler-repair"),("Flood-damaged equipment","Shore and low-lying areas","emergency-hvac-repair"),("Salt-air corrosion","Shore towns","ac-repair"),("Humid summers","Statewide","indoor-air-quality")])

S["NM"] = dict(
 zones="3–5", region="Southwest",
 lic=("state", "New Mexico Regulation and Licensing Department, Construction Industries Division (mechanical licenses)", "New Mexico licenses mechanical (HVAC) contractors through the Construction Industries Division."),
 cities=["Albuquerque","Las Cruces","Rio Rancho","Santa Fe","Roswell","Farmington","Hobbs","Clovis","Carlsbad","Alamogordo","Gallup","Los Lunas"],
 climate="New Mexico is dry and sunny, with hot summers in the south and east and cold winters at higher elevations. Albuquerque and Santa Fe sit high enough for cold nights and snow, while Las Cruces and the southern deserts are warmer year-round.",
 local="About 6 in 10 New Mexico households heat with natural gas. Low humidity makes evaporative (swamp) coolers common, and many homes are converting to refrigerated air or heat pumps. Altitude affects gas appliance setup, and adobe and older homes may lack ducts.",
 problems=[("Swamp cooler to refrigerated air","Older homes","ac-installation"),("Furnace set-up at altitude","Santa Fe and Albuquerque","furnace-repair"),("Dust-clogged coils","Desert areas","hvac-maintenance"),("Homes without ducts","Adobe and older homes","mini-split-installation")])

S["NY"] = dict(
 zones="4–6", region="North",
 lic=("local", "Cities and counties (for example New York City Department of Buildings)", "New York has no single statewide HVAC contractor license; New York City and other municipalities license and permit HVAC work locally."),
 cities=["New York City","Buffalo","Rochester","Yonkers","Syracuse","Albany","New Rochelle","Mount Vernon","Schenectady","Utica","White Plains","Long Island"],
 climate="New York ranges from the coastal climate of New York City and Long Island to the cold, snowy upstate cities of Buffalo, Rochester and Syracuse, where lake-effect snow is common. Summers are warm and humid statewide.",
 local="Six in ten New York households heat with natural gas and one in five with heating oil. Many older buildings use steam boilers. State programs encourage heat pump conversions, and lake-effect snow can block furnace vents and outdoor units upstate.",
 problems=[("Steam boiler problems","Older buildings and homes","boiler-repair"),("Snow-blocked vents","Lake-effect areas upstate","furnace-repair"),("Oil-to-heat-pump conversions","Homes on heating oil","heat-pump-installation"),("No ducts for cooling","Apartments and older homes","mini-split-installation")])

S["NC"] = dict(
 zones="3–5", region="Southeast",
 lic=("state", "North Carolina State Board of Examiners of Plumbing, Heating and Fire Sprinkler Contractors", "North Carolina licenses heating and air-conditioning contractors through this state board."),
 cities=["Charlotte","Raleigh","Greensboro","Durham","Winston-Salem","Fayetteville","Cary","Wilmington","High Point","Concord","Asheville","Greenville"],
 climate="North Carolina runs from humid coastal plains to cooler mountains. The Piedmont around Charlotte, Raleigh and Greensboro has hot summers and mild winters with occasional ice. The mountains around Asheville and Boone get much colder winters, and the coast deals with hurricanes.",
 local="Almost 7 in 10 North Carolina households heat with electricity, so heat pumps are everywhere. Hurricane Helene in 2024 caused severe flooding in western North Carolina, and coastal storms bring salt air and flooding to the Outer Banks and Wilmington area.",
 problems=[("Heat pump backup heat use","Ice storms and mountain winters","heat-pump-repair"),("Storm and flood damage","Coast and western mountains","emergency-hvac-repair"),("Humidity and crawlspace moisture","Piedmont and coastal homes","indoor-air-quality"),("Two-story comfort problems","Suburban Charlotte and Raleigh","hvac-repair")])

S["ND"] = dict(
 zones="6–7", region="North",
 lic=("local", "Cities, plus state licensing for plumbing and electrical work", "North Dakota has no statewide HVAC contractor license; contractors register with the state, and cities such as Fargo and Bismarck permit mechanical work."),
 cities=["Fargo","Bismarck","Grand Forks","Minot","West Fargo","Williston","Dickinson","Mandan","Jamestown","Wahpeton","Devils Lake","Valley City"],
 climate="North Dakota has very cold, windy winters and warm summers. Arctic air regularly pushes temperatures well below zero, and blizzards are common on the open plains. Short summers can still bring heat and humidity in the Red River Valley.",
 local="About 4 in 10 North Dakota households heat with natural gas, 4 in 10 with electricity, and about one in seven with petroleum products, mainly propane. Furnace or boiler failures in deep cold are emergencies, and backup heat is a must.",
 problems=[("No heat in extreme cold","Statewide winters","emergency-hvac-repair"),("Propane furnaces","Rural homes","furnace-repair"),("Electric heat costs","All-electric homes","heat-pump-installation"),("Dry winter air","Heating season","indoor-air-quality")])

S["OH"] = dict(
 zones="4–5", region="North",
 lic=("state", "Ohio Construction Industry Licensing Board (OCILB) — HVAC contractor license", "Ohio licenses commercial HVAC contractors through OCILB; many cities also register or license residential HVAC contractors."),
 cities=["Columbus","Cleveland","Cincinnati","Toledo","Akron","Dayton","Parma","Canton","Youngstown","Lorain","Hamilton","Springfield"],
 climate="Ohio has cold, cloudy winters and warm, humid summers. Northeast Ohio near Cleveland gets lake-effect snow, while southern Ohio around Cincinnati is milder in winter and more humid in summer. Nearly two-thirds of households heat with natural gas.",
 local="Ohio's large stock of older homes in Cleveland, Toledo and Dayton includes many aging furnaces and some boilers. Humid summers make basement dehumidification and properly sized air conditioning important.",
 problems=[("Aging gas furnaces","Older city homes","furnace-repair"),("Lake-effect snow on vents","Northeast Ohio","furnace-repair"),("Damp basements","Humid summers","indoor-air-quality"),("Furnace + AC replacement","Homes from the 1990s and 2000s","hvac-replacement")])
