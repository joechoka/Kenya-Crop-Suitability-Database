"""Greenhouse and controlled-environment layer (greenhouses, shade nets,
dark growing rooms for mushrooms, indoor racks) for the Kenya Crop Suitability Database.

Writes data/greenhouse_crops.csv, data/greenhouse_suitability_matrix.csv and
data/json/greenhouse.json from the county AEZ zones in the master file.

Ratings: S = good zone; M = possible with extra cooling, heating,
shading or water investment; blank = not practical.

    python3 scripts/greenhouse.py
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MASTER = os.path.join(ROOT, "data", "raw", "caips_master.csv")

# crop, category, type, growing system, best AEZ, workable AEZ, altitude (m), day temperature (C), Kenyan hubs, note
CROPS = [
    ("Tomatoes", "Vegetables", "warm", "Greenhouse", "UM, LM", "LH; hot lowlands with ventilation", "900-2,000", "21-27", "Kajiado (Kitengela, Isinya), Kiambu, Machakos, Kirinyaga, Nakuru, Murang'a", "Kenya's most common greenhouse crop; whitefly, Tuta absoluta and bacterial wilt are the main risks"),
    ("Capsicum (sweet pepper)", "Vegetables", "warm", "Greenhouse", "UM, LM", "LH; hot lowlands with shade nets", "900-2,000", "21-29", "Kiambu, Kajiado, Machakos, Nakuru, Meru", "Coloured varieties fetch premium prices in supermarkets and hotels"),
    ("Cucumber (English)", "Vegetables", "warm", "Greenhouse", "UM, LM", "LH; coast with good ventilation", "600-1,900", "24-28", "Kiambu, Machakos, Kajiado, Kilifi, Nakuru", "Fast crop, first harvest in about 6 weeks"),
    ("Chillies", "Vegetables", "warm", "Greenhouse or shade net", "LM, UM", "Coastal lowlands, inland lowlands with water", "0-1,800", "21-30", "Kilifi, Kwale, Machakos, Kirinyaga", "Export chillies are mostly field-grown; greenhouses help with clean, uniform fruit"),
    ("Courgette", "Vegetables", "warm", "Greenhouse", "UM, LM", "LH", "900-2,000", "18-24", "Kiambu, Nakuru, Machakos", ""),
    ("Brinjal (eggplant)", "Vegetables", "warm", "Greenhouse", "LM, UM", "Hot lowlands with water", "0-1,500", "22-30", "Machakos, Kirinyaga, Kajiado, Mombasa peri-urban", ""),
    ("Sweet melon", "Fruits", "warm", "Greenhouse", "LM, UM", "Hot lowlands with water", "0-1,600", "24-30", "Machakos, Kajiado, Kilifi", ""),
    ("Watermelon (seedless, trellised)", "Fruits", "warm", "Greenhouse", "LM", "Hot lowlands with water", "0-1,500", "24-30", "Kilifi, Machakos, Kajiado", ""),
    ("French beans", "Vegetables", "warm", "Greenhouse or shade net", "UM", "LM, LH", "1,000-2,000", "18-25", "Kirinyaga, Murang'a, Meru, Laikipia", "Export crop; greenhouse use is mainly for seed and premium fine beans"),
    ("Lettuce and salad greens", "Vegetables", "cool", "Greenhouse, shade net or hydroponic", "LH, UM", "UH; lowlands with shade nets", "1,500-2,500", "15-20", "Kiambu (Limuru), Nyeri, Nakuru, Nairobi peri-urban", "Hydroponic lettuce suits urban and peri-urban markets"),
    ("Kale and spinach", "Vegetables", "cool", "Greenhouse or shade net", "UM, LH", "LM, UH", "1,200-2,400", "15-24", "Kiambu, Nairobi peri-urban, Nakuru, Nyeri", "Usually field-grown; greenhouses give clean, year-round supply"),
    ("Herbs (basil, coriander, mint, parsley)", "Herbs & spices", "cool", "Greenhouse or shade net", "UM, LH", "LM with shade", "1,000-2,300", "18-25", "Kiambu, Nairobi peri-urban, Laikipia, Nakuru", "Export and hotel markets; basil prefers the warmer end of the range"),
    ("Strawberries", "Fruits", "cool", "Greenhouse", "LH, UM", "UH", "1,500-2,500", "15-25", "Kiambu, Nyeri, Nakuru, Murang'a", "Tabletop and vertical systems reduce disease"),
    ("Roses", "Floriculture & ornamentals", "cool", "Greenhouse", "LH, UH", "UM", "1,800-2,700", "17-25", "Nakuru (Naivasha), Nyandarua (Ol Kalou), Laikipia, Meru (Timau), Uasin Gishu, Kiambu", "Kenya's leading flower export; large farms dominate"),
    ("Carnations", "Floriculture & ornamentals", "cool", "Greenhouse", "LH, UH", "UM", "1,800-2,600", "15-20", "Nakuru, Nyandarua, Laikipia, Kiambu", ""),
    ("Chrysanthemum and flower cuttings", "Floriculture & ornamentals", "cool", "Greenhouse", "UM, LH", "LM", "1,200-2,200", "18-24", "Kiambu (Thika, Ruiru), Murang'a, Machakos, Kirinyaga, Nakuru", "Rooted cuttings for export to Europe"),
    ("Vegetable seedlings (nurseries)", "Nursery & propagation", "any", "Greenhouse or shade house", "UM, LM, LH", "All zones with water", "0-2,500", "20-25", "Every county; largest around Nairobi, Kiambu, Machakos, Nakuru", "Grafted tomato and pepper seedlings add value"),
    ("Fruit tree seedlings (grafted)", "Nursery & propagation", "any", "Shade house", "UM, LM, LH", "All zones with water", "0-2,400", "20-28", "Murang'a, Kiambu, Meru, Embu, Machakos", "Avocado, mango and citrus grafting under shade nets"),
    ("Microgreens", "Vegetables", "any", "Indoor racks with grow lights", "All zones", "All zones (indoor)", "Any", "18-24", "Nairobi, Kiambu, Mombasa, Kisumu", "Grown indoors on racks; urban hotel and restaurant market"),
    ("Mushrooms (oyster)", "Mushrooms", "any", "Dark growing room", "All zones", "Hot lowlands need cooling", "Any", "20-28", "Kiambu, Nairobi, Nakuru, Vihiga, Kakamega", "Grown in dark growing houses, not glass greenhouses"),
    ("Mushrooms (button)", "Mushrooms", "cool", "Dark growing room, climate-controlled", "LH, UM", "Other zones with climate control", "1,500+", "16-18", "Kiambu, Nakuru", "Needs cooler, tightly controlled rooms"),
    ("Mushrooms (shiitake)", "Mushrooms", "cool", "Dark growing room (logs or sawdust blocks)", "UM, LH", "LM with cooling", "1,200+", "16-24", "Kiambu, Nairobi, Nakuru, Nyeri", "Higher price than oyster; slower cycle of 3 to 4 months to first flush"),
    ("Mushrooms (reishi, Ganoderma)", "Mushrooms", "any", "Dark growing room", "All zones", "Hot lowlands need humidity control", "Any", "25-30", "Kiambu, Kakamega, Nairobi", "Medicinal mushroom, sold dried or as powder and tea"),
    ("Hydroponic fodder (barley, maize)", "Fodder & pasture", "any", "Indoor sprouting room", "All zones", "All zones", "Any", "18-24", "Promoted in arid and semi-arid counties and peri-urban dairies", "Sprouted fodder in 7 to 8 days; needs reliable water"),
]

ZONES = {"UH", "LH", "UM", "LM", "IL", "CL"}


def zones(text):
    return {z for z in ZONES if z in text}


def rate(kind, crop, county, potential, zs):
    arid = potential == "ASAL"
    urban = county in ("Nairobi", "Mombasa")
    if crop.startswith("Mushrooms (shiitake)"):
        return "S" if county == "Nairobi" or zs & {"LH", "UH", "UM"} and not arid else "M"
    if crop.startswith(("Microgreens", "Mushrooms (oyster)", "Mushrooms (reishi", "Hydroponic", "Vegetable seedlings", "Fruit tree")):
        if crop.startswith(("Microgreens", "Mushrooms (oyster)", "Mushrooms (reishi", "Hydroponic")):
            return "S"
        return "M" if arid else "S"
    if kind == "warm":
        if county == "Nairobi":
            return "S"
        if arid or county == "Mombasa":
            return "M"
        if zs & {"UM", "LM"}:
            return "S"
        return "M"  # cool highlands (e.g. Nyandarua) or coast lowlands
    # cool-season crops and flowers
    if county == "Nairobi":
        return "S"
    if arid or urban:
        return "M" if not crop.startswith(("Roses", "Carnations")) else ""
    if zs & {"LH", "UH"}:
        return "S"
    if "UM" in zs:
        return "M"
    return "M" if not crop.startswith(("Roses", "Carnations", "Mushrooms (button)")) else ""


def main():
    rows = sorted(csv.DictReader(open(MASTER, encoding="utf-8-sig")),
                  key=lambda r: r["County"].replace("_", " "))
    names = [c[0] for c in CROPS]
    grid = []
    for r in rows:
        county = r["County"].replace("Tharaka_Nithi", "Tharaka Nithi")
        zs = zones(r["AEZ_Zones"])
        grid.append([county, r["AEZ_Zones"]] + [rate(c[2], c[0], county, r["AEZ_Potential"], zs) for c in CROPS])

    out = os.path.join(ROOT, "data")
    with open(os.path.join(out, "greenhouse_suitability_matrix.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["county", "aez_zones"] + names)
        w.writerows(grid)

    LBL = {"S": "Good zone", "M": "Possible with extra investment"}
    crops_out = []
    with open(os.path.join(out, "greenhouse_crops.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["crop", "category", "season_type", "growing_system", "best_aez", "workable_aez", "altitude_m",
                    "day_temperature_c", "kenya_hubs", "notes", "counties_good", "counties_possible"])
        for i, c in enumerate(CROPS):
            good = [g[0] for g in grid if g[i + 2] == "S"]
            poss = [g[0] for g in grid if g[i + 2] == "M"]
            w.writerow(list(c) + ["; ".join(good), "; ".join(poss)])
            crops_out.append({"crop": c[0], "category": c[1], "season_type": c[2], "growing_system": c[3],
                              "best_aez": c[4], "workable_aez": c[5], "altitude_m": c[6],
                              "day_temperature_c": c[7], "kenya_hubs": c[8], "notes": c[9] or None,
                              "counties": {LBL["S"]: good, LBL["M"]: poss}})
    os.makedirs(os.path.join(out, "json"), exist_ok=True)
    json.dump(crops_out, open(os.path.join(out, "json", "greenhouse.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(len(CROPS), "greenhouse crops")


if __name__ == "__main__":
    main()
