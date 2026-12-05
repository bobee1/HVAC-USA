S = {}

S["OK"] = dict(
 zones="3–4", region="Southeast",
 lic=("state", "Oklahoma Construction Industries Board (mechanical licenses)", "Oklahoma licenses mechanical (HVAC) contractors and journeymen through the Construction Industries Board."),
 cities=["Oklahoma City","Tulsa","Norman","Broken Arrow","Edmond","Lawton","Moore","Midwest City","Enid","Stillwater","Owasso","Shawnee"],
 climate="Oklahoma has hot summers, cold snaps in winter, and fast weather changes. Severe storms, hail and tornadoes are common in spring. Summers bring long runs of heat, while winter ice storms can knock out power.",
 local="About half of Oklahoma households heat with natural gas and about two in five with electricity, and almost all use air conditioning. Hail and wind regularly damage outdoor units, and the February 2021 winter storm showed how hard sustained cold can be on heat pumps.",
 problems=[("Hail-damaged condensers","Spring storm season","ac-repair"),("Heat pumps struggling in deep cold","Winter storms","heat-pump-repair"),("Summer AC failures","Oklahoma City and Tulsa","ac-repair"),("Storm-related electrical damage","Spring and summer","hvac-repair")])

S["OR"] = dict(
 zones="4–5", region="North",
 lic=("state", "Oregon Construction Contractors Board (CCB)", "Oregon requires contractors to be licensed with the CCB, and HVAC work may also need specialty electrical or limited energy licenses."),
 cities=["Portland","Eugene","Salem","Gresham","Hillsboro","Bend","Beaverton","Medford","Springfield","Corvallis","Albany","Tigard"],
 climate="Western Oregon has mild, wet winters and dry summers, while central and eastern Oregon around Bend are drier with colder winters and hotter summer days. The June 2021 heat dome pushed Portland to 116°F, and many homes without air conditioning have since added heat pumps.",
 local="Over half of Oregon households heat with electricity, and heat pumps are the standard upgrade. Damp winters in the Willamette Valley make moisture control important, and wildfire smoke affects air quality in late summer.",
 problems=[("No cooling in heat waves","Older Portland-area homes","heat-pump-installation"),("Wildfire smoke","Late summer statewide","indoor-air-quality"),("Damp crawlspaces","Willamette Valley","indoor-air-quality"),("Furnace and heat pump service","Central Oregon winters","heat-pump-repair")])

S["PA"] = dict(
 zones="4–6", region="North",
 lic=("local", "Cities and municipalities (for example Philadelphia and Pittsburgh)", "Pennsylvania has no statewide HVAC contractor license; Philadelphia, Pittsburgh and other municipalities license and permit HVAC work, and home improvement contractors register with the Attorney General."),
 cities=["Philadelphia","Pittsburgh","Allentown","Reading","Erie","Scranton","Bethlehem","Lancaster","Harrisburg","York","State College","Wilkes-Barre"],
 climate="Pennsylvania has cold winters and warm, humid summers. Erie gets heavy lake-effect snow. The central mountains are colder. The southeast, around Philadelphia, is milder. Over half of homes heat with natural gas.",
 local="Old homes in Philadelphia, Pittsburgh and small towns often have steam or hot-water boilers. About one in six homes use oil or propane. More homes here heat with coal than in any other state, though the count is small.",
 problems=[("Old steam boilers","Rowhouses and older homes","boiler-repair"),("Oil and propane heating","Rural and older homes","furnace-repair"),("Lake-effect snow on vents","Erie area","furnace-repair"),("No ducts for cooling","Rowhouses","mini-split-installation")])

S["RI"] = dict(
 zones="5", region="North",
 lic=("state", "Rhode Island Department of Labor and Training (pipefitter and refrigeration licenses) and the Contractors' Registration and Licensing Board", "Rhode Island licenses pipefitters and refrigeration technicians through the Department of Labor and Training, and contractors register with the state."),
 cities=["Providence","Warwick","Cranston","Pawtucket","East Providence","Woonsocket","Cumberland","Coventry","North Providence","South Kingstown","West Warwick","Newport"],
 climate="Rhode Island has cold, snowy winters and warm, humid summers, moderated by Narragansett Bay and the ocean. Coastal areas are milder but windy and damp, and nor'easters and tropical storms can bring flooding and outages.",
 local="About half of Rhode Island households heat with natural gas and about 3 in 10 with heating oil, nearly four times the national average. Only about one-third have central air conditioning, so ductless systems are popular in older triple-deckers and colonials.",
 problems=[("Oil boiler service","Homes on heating oil","boiler-repair"),("No ducts for cooling","Triple-deckers and older homes","mini-split-installation"),("Salt-air corrosion","Coastal homes","ac-repair"),("Oil-to-heat-pump conversions","Homes cutting fuel costs","heat-pump-installation")])

S["SC"] = dict(
 zones="3", region="Southeast",
 lic=("state", "South Carolina Department of Labor, Licensing and Regulation (Contractor's Licensing Board / Residential Builders Commission)", "South Carolina licenses mechanical (HVAC) contractors through LLR; residential specialty HVAC work is registered with the Residential Builders Commission."),
 cities=["Charleston","Columbia","North Charleston","Mount Pleasant","Rock Hill","Greenville","Summerville","Goose Creek","Sumter","Spartanburg","Myrtle Beach","Hilton Head Island"],
 climate="South Carolina has hot, humid summers and mild winters. The Lowcountry around Charleston and Hilton Head is very humid, the Midlands around Columbia gets some of the hottest summer days in the Southeast, and the Upstate around Greenville is a little cooler with occasional ice.",
 local="7 in 10 South Carolina households heat with electricity and 95% use air conditioning, so heat pumps run most of the year. Coastal homes face salt air and hurricanes, and high humidity makes drain-line and mold problems common.",
 problems=[("Clogged condensate drains","Statewide cooling season","hvac-maintenance"),("Salt-air corrosion","Lowcountry and Grand Strand","ac-repair"),("Humidity and mold","Coastal homes","indoor-air-quality"),("Storm damage","Hurricane season","emergency-hvac-repair")])

S["SD"] = dict(
 zones="5–6", region="North",
 lic=("local", "Cities (for example Sioux Falls and Rapid City), plus state licensing for plumbing and electrical work", "South Dakota does not issue a statewide HVAC contractor license; cities license or permit mechanical work locally."),
 cities=["Sioux Falls","Rapid City","Aberdeen","Brookings","Watertown","Mitchell","Yankton","Huron","Pierre","Spearfish","Vermillion","Box Elder"],
 climate="South Dakota has very cold, windy winters and hot summers. Eastern South Dakota around Sioux Falls is more humid, while the west around Rapid City and the Black Hills is drier with chinook winds that can bring sudden warm-ups.",
 local="Almost half of South Dakota households heat with natural gas, about one-third with electricity, and about one in six with petroleum products, mostly propane. Blizzards and Arctic cold make furnace reliability critical.",
 problems=[("No heat in blizzards","Statewide winters","emergency-hvac-repair"),("Propane furnaces","Rural homes","furnace-repair"),("Electric heat costs","All-electric homes","heat-pump-installation"),("Hail damage","Summer storms","ac-repair")])

S["TN"] = dict(
 zones="3–4", region="Southeast",
 lic=("state", "Tennessee Board for Licensing Contractors (HVAC classification)", "Tennessee licenses HVAC contractors through the Board for Licensing Contractors for larger jobs, and many cities and counties license smaller jobs locally."),
 cities=["Nashville","Memphis","Knoxville","Chattanooga","Clarksville","Murfreesboro","Franklin","Johnson City","Jackson","Hendersonville","Kingsport","Smyrna"],
 climate="Tennessee has hot, humid summers and cool winters, with colder weather in the eastern mountains around Knoxville and the Smokies and milder, more humid conditions around Memphis. Ice storms and occasional snow test heating systems.",
 local="About two-thirds of Tennessee households heat with electricity, so heat pumps are the most common system. Severe spring storms and tornadoes, such as the March 2020 Nashville tornado, can damage outdoor units, and humid summers make dehumidification important.",
 problems=[("Heat pump backup heat use","Winter cold snaps","heat-pump-repair"),("Storm damage","Spring storm season","emergency-hvac-repair"),("Humidity","Memphis and Middle Tennessee","indoor-air-quality"),("Upstairs comfort","Two-story suburban homes","hvac-repair")])

S["TX"] = dict(
 zones="2–4", region="Southeast",
 lic=("state", "Texas Department of Licensing and Regulation (TDLR) — Air Conditioning and Refrigeration Contractor license", "Texas licenses air-conditioning and refrigeration contractors through TDLR; you can look up a license on the TDLR website."),
 cities=["Houston","San Antonio","Dallas","Austin","Fort Worth","El Paso","Arlington","Corpus Christi","Plano","Lubbock","Laredo","Irving"],
 climate="Texas is huge and varied. Houston and the Gulf Coast are hot and very humid, Dallas–Fort Worth and Austin have long, hot summers with occasional ice storms, and El Paso and West Texas are dry desert. The Panhandle around Amarillo has cold, windy winters. February 2021's Winter Storm Uri showed how quickly freezing weather can overwhelm heating systems.",
 local="About six in ten Texas households heat with electricity and almost all homes have air conditioning. Long cooling seasons wear out capacitors and compressors, attic ducts lose cool air in summer, and Gulf Coast humidity drives mold and drain-line problems. Hurricanes such as Harvey in 2017 and Beryl in 2024 caused flooding and long outages.",
 problems=[("AC failures in long heat waves","Statewide summers","ac-repair"),("Humidity and mold","Houston and the Gulf Coast","indoor-air-quality"),("Heat pumps in hard freezes","Statewide winter storms","heat-pump-repair"),("Hot attic ductwork","Single-story homes","air-duct-cleaning")])

S["UT"] = dict(
 zones="3–6", region="North",
 lic=("state", "Utah Division of Professional Licensing (DOPL) — HVAC contractor classification", "Utah licenses contractors, including HVAC specialty classifications, through DOPL."),
 cities=["Salt Lake City","West Valley City","West Jordan","Provo","St. George","Orem","Sandy","Ogden","Lehi","South Jordan","Layton","Logan"],
 climate="Utah has dry air, hot summers and cold winters along the Wasatch Front, with heavy snow in the mountains. St. George in the southwest is desert-hot with mild winters. Winter inversions trap pollution in the Salt Lake valley.",
 local="Almost 8 in 10 Utah households heat with natural gas, the highest share of any state. Altitude affects furnace setup, and winter inversions make good filtration important. Evaporative coolers are still common in older homes.",
 problems=[("Poor air during inversions","Salt Lake valley winters","indoor-air-quality"),("Furnace set-up and service","Wasatch Front","furnace-repair"),("AC strain in desert heat","St. George area","ac-repair"),("Swamp cooler to central air","Older homes","ac-installation")])

S["VT"] = dict(
 zones="6", region="North",
 lic=("local", "State licensing for gas, oil and electrical work through the Vermont Department of Public Safety and Office of Professional Regulation", "Vermont does not issue a single statewide HVAC contractor license; gas, oil burner and electrical work require state licenses."),
 cities=["Burlington","South Burlington","Rutland","Essex Junction","Barre","Montpelier","Winooski","St. Albans","Newport","Vergennes","Middlebury","Brattleboro"],
 climate="Vermont has long, cold, snowy winters and short, mild summers. Only 7% of Vermont homes use central air conditioning, the lowest share of any state, but hotter summers are driving interest in heat pumps that also cool.",
 local="About one in nine Vermont households heat with wood, the largest share of any state, and almost 6 in 10 use fuel oil, kerosene or propane. Natural gas is mostly limited to the Greater Burlington area. Cold-climate heat pumps are a common upgrade.",
 problems=[("Oil and propane heating","Homes statewide","boiler-repair"),("Adding cold-climate heat pumps","Homes cutting fuel use","heat-pump-installation"),("Frozen pipes when heat fails","Deep winter","emergency-hvac-repair"),("Adding cooling","Homes without AC","mini-split-installation")])

S["VA"] = dict(
 zones="4–5", region="Southeast",
 lic=("state", "Virginia Department of Professional and Occupational Regulation (DPOR), Board for Contractors — HVAC specialty", "Virginia licenses HVAC contractors and tradesmen through DPOR."),
 cities=["Virginia Beach","Chesapeake","Norfolk","Arlington","Richmond","Newport News","Alexandria","Hampton","Roanoke","Portsmouth","Suffolk","Lynchburg"],
 climate="Virginia has humid summers and moderately cold winters. Hampton Roads and the coast are milder and more humid, Northern Virginia and Richmond have hot summers and cold snaps, and the Blue Ridge and southwest are colder with more snow.",
 local="Almost 6 in 10 Virginia households heat with electricity, so heat pumps are common, and one in three use natural gas. Coastal homes face salt air and hurricanes, and Northern Virginia's townhomes often have tight equipment spaces.",
 problems=[("Heat pump backup heat use","Cold snaps statewide","heat-pump-repair"),("Salt-air corrosion","Hampton Roads","ac-repair"),("Humidity","Coastal Virginia","indoor-air-quality"),("Tight equipment spaces","Northern Virginia townhomes","hvac-repair")])

S["WA"] = dict(
 zones="4–6", region="North",
 lic=("state", "Washington State Department of Labor & Industries (contractor registration and electrical specialty certificates)", "Washington requires HVAC contractors to register with Labor & Industries, and HVAC/refrigeration electrical work needs a specialty certification."),
 cities=["Seattle","Spokane","Tacoma","Vancouver","Bellevue","Kent","Everett","Renton","Spokane Valley","Federal Way","Yakima","Kirkland"],
 climate="Western Washington around Seattle and Tacoma has mild, damp winters and dry summers, while eastern Washington around Spokane and Yakima has colder winters and hotter summers. The June 2021 heat dome set records across the region and led many homes to add cooling.",
 local="Three in five Washington households heat with electricity, and heat pumps are the standard upgrade. Damp winters make moisture control important, and wildfire smoke affects summer air quality, especially east of the Cascades.",
 problems=[("No cooling in heat waves","Older western Washington homes","heat-pump-installation"),("Wildfire smoke","Summer, especially east of the Cascades","indoor-air-quality"),("Damp crawlspaces","Western Washington","indoor-air-quality"),("Furnace service","Spokane and eastern Washington","furnace-repair")])

S["WV"] = dict(
 zones="4–5", region="North",
 lic=("state", "West Virginia Division of Labor (HVAC technician and contractor licensing)", "West Virginia licenses HVAC technicians and contractors through the Division of Labor."),
 cities=["Charleston","Huntington","Morgantown","Parkersburg","Wheeling","Weirton","Fairmont","Martinsburg","Beckley","Clarksburg","South Charleston","Teays Valley"],
 climate="West Virginia's mountains bring cold, snowy winters and warm, humid summers, with river valleys around Charleston and Huntington more humid and higher areas colder. Flooding in narrow valleys can affect basements and outdoor equipment.",
 local="Almost half of West Virginia households heat with electricity and 4 in 10 with natural gas, and about 1 in 14 use petroleum products. Older homes in mountain towns often have aging furnaces or boilers.",
 problems=[("Flooded equipment","River valleys","emergency-hvac-repair"),("Heat pump backup heat","Mountain winters","heat-pump-repair"),("Aging furnaces","Older homes","furnace-repair"),("Damp basements","Humid summers","indoor-air-quality")])

S["WI"] = dict(
 zones="6–7", region="North",
 lic=("state", "Wisconsin Department of Safety and Professional Services (HVAC contractor and qualifier credentials)", "Wisconsin credentials HVAC contractors and qualifiers through the Department of Safety and Professional Services."),
 cities=["Milwaukee","Madison","Green Bay","Kenosha","Racine","Appleton","Waukesha","Eau Claire","Oshkosh","Janesville","West Allis","La Crosse"],
 climate="Wisconsin has long, cold winters and warm, humid summers. Northern Wisconsin is colder and snowier, while the southeast around Milwaukee is moderated slightly by Lake Michigan. About two-thirds of households heat with natural gas.",
 local="About one in eight Wisconsin households heat with petroleum products, mostly propane, in rural areas. Deep cold stresses furnaces, and high-efficiency furnace vents can be blocked by snow and ice.",
 problems=[("Furnace failures in deep cold","Statewide winters","furnace-repair"),("Snow-blocked vents","High-efficiency furnaces","furnace-repair"),("Propane heating","Rural Wisconsin","furnace-repair"),("Dry winter air","Heating season","indoor-air-quality")])

S["WY"] = dict(
 zones="5–7", region="North",
 lic=("local", "Cities and counties, plus state electrical licensing", "Wyoming has no statewide HVAC contractor license; cities such as Cheyenne and Casper license and permit mechanical work locally."),
 cities=["Cheyenne","Casper","Gillette","Laramie","Rock Springs","Sheridan","Green River","Evanston","Riverton","Jackson","Cody","Rawlins"],
 climate="Wyoming has cold, windy winters, short summers, and high elevation across most of the state. Wind chill is a major factor on the plains around Cheyenne and Laramie, and mountain towns like Jackson have long, snowy heating seasons.",
 local="Almost one out of four Wyoming households relies on electricity for primary heat. High altitude affects furnace setup, and strong winds increase heat loss and can damage outdoor units.",
 problems=[("No heat in wind-driven cold","Statewide winters","emergency-hvac-repair"),("Furnace set-up at altitude","High-elevation towns","furnace-repair"),("Propane heating","Rural Wyoming","furnace-repair"),("Dry indoor air","Heating season","indoor-air-quality")])
