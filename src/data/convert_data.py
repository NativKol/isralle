import json

with open('israel.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for item in data.get('features', []):
    props = item.get('properties', {})
    geometry = item.get("geometry", {})
    coords = geometry.get("coordinates")

    city_name = props.get('MUN_ENG')
    print(f"Processing city: {city_name}")
    props["featurecla"] = "Admin-0 sovereignty"
    props["scalerank"] = 0
    props["ADMIN"] = f"{city_name}"
    props["GEOU_DIF"] = 0
    props["GEOUNIT"] = f"{city_name}"
    props["SUBUNIT"] = f"{city_name}"
    props["NAME"] = f"{city_name}"
    props["NAME_LONG"] = f"{city_name}"
    props["BRK_NAME"] = f"{city_name}"
    props["BRK_GROUP"] = ""
    props["ABBREV"] = f"{city_name}"
    props["POSTAL"] = "IS"
    props["FORMAL_EN"] = f"State of {city_name}"
    props["FORMAL_FR"] = ""
    props["NAME_SORT"] = f"{city_name}"
    props["NAME_ALT"] = ""
    props["ISO_A2"] = "IL"
    props["ISO_A2_EH"] = "-99"
    props["WB_A2"] = "-99"
    props["WB_A3"] = "-99"
    props["WOE_NOTE"] = "No WOE equivalent."
    props["CONTINENT"] = "Asia"
    props["REGION_UN"] = "Asia"
    props["SUBREGION"] = "Western Asia"
    props["REGION_WB"] = "Middle East & North Africa"
    props["NAME_LEN"] = len(city_name)
    props["LONG_LEN"] = 8
    props["ABBREV_LEN"] = 4
    props["FLAG"] = "IL"
    props["NAME_AR"] = city_name
    props["NAME_BN"] = city_name
    props["NAME_DE"] = city_name
    props["NAME_EN"] = props.pop("MUN_ENG")
    props["NAME_ES"] = city_name
    props["NAME_FA"] = city_name
    props["NAME_FR"] = city_name
    props["NAME_EL"] = city_name
    props["NAME_HE"] = props.pop("MUN_HEB")
    props["NAME_HI"] = city_name
    props["NAME_HU"] = city_name
    props["NAME_ID"] = city_name
    props["NAME_IT"] = city_name
    props["NAME_JA"] = city_name
    props["NAME_KO"] = city_name
    props["NAME_NL"] = city_name
    props["NAME_PL"] = city_name
    props["NAME_PT"] = city_name
    props["NAME_RU"] = city_name
    props["NAME_SV"] = city_name
    props["NAME_TR"] = city_name
    props["NAME_UK"] = city_name
    props["NAME_UR"] = city_name
    props["NAME_VI"] = city_name
    props["NAME_ZH"] = city_name
    props["NAME_ZHT"] = city_name
    item["properties"] = props
    
    if coords and coords[0] and coords[0][0]:
        first_coord = coords[0][0]  # [lon, lat]
        item["bbox"] = first_coord

with open("output.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)