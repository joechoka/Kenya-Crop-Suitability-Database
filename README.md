# Kenya Crop Suitability Database

A county-level reference dataset for Kenya's 47 counties that brings together two things:

1. **County Aggregation and Industrial Parks (CAIPs):** where each park is (or is planned), its priority value chains and its status.
2. **Crop suitability:** a rating of 194 crops, trees and ornamental plants for every county, grouped into 15 categories, based on agro-ecological zones (AEZ).

It is built to support agribusiness planning, value-chain targeting and agricultural credit decisions, such as choosing where an aggregation centre, a processor or a credit guarantee product is likely to find a reliable supply base.

## What is in the repository

| File | What it holds |
|---|---|
| `data/caip_sites.csv` | One row per county: CAIP ward and site, value chains, status notes, AEZ zones and potential, AFA edible oil project coverage, nearest KALRO centre, sources |
| `data/crop_suitability_matrix.csv` | Counties × 194 crops, one rating code per cell (wide format, for spreadsheets) |
| `data/crop_suitability_long.csv` | The same ratings as one row per county and crop, with category and rating label (long format, for analysis and dashboards) |
| `data/crop_list.csv` | Each crop with its category, the number of counties per rating, and the counties rated suitable |
| `data/greenhouse_crops.csv` | 24 greenhouse and controlled-environment crops (greenhouses, shade nets, dark growing rooms for mushrooms, indoor racks) with their growing system, best and workable AEZs, altitude and temperature range, Kenyan production hubs, and the counties rated good or possible |
| `data/greenhouse_suitability_matrix.csv` | Counties × 24 greenhouse and controlled-environment crops: S = good zone, M = possible with extra cooling, heating, shading or water investment |
| `data/raw/caips_master.csv` | The master file the others are generated from |
| `scripts/export_data.py` | Regenerates the four data files from the master file |
| `scripts/greenhouse.py` | Regenerates the greenhouse files from the county AEZ zones |
| `docs/legend_and_sources.md` | Rating codes, AEZ codes, method and sources |
| `data/json/` | The same data as JSON (`counties.json`, `crops.json`, `meta.json`, `greenhouse.json`) for websites and apps |
| `docs/INTEGRATION.md` | Stable links and examples for plugging websites, business plans, Excel and Google Sheets into this database |

## Plugging other projects in

This repository is the single source of truth: other projects read from its stable links rather than keeping copies. See [docs/INTEGRATION.md](docs/INTEGRATION.md).

## Rating codes

| Code | Meaning |
|---|---|
| **S** | Suitable: rain-fed production fits the county's main agro-ecological zones |
| **M** | Marginal, or suited only to some zones or pockets of the county |
| **I** | Irrigation only |
| **C** | Controlled environment (greenhouse or growing house), possible in any county |
| blank | Not suited |

## Crop categories

Cereals & grains · Pulses & legumes · Oil crops · Roots & tubers · Vegetables · Fruits · Nuts · Herbs & spices · Essential oils & medicinal · Mushrooms · Industrial & cash crops · Gums & resins · Floriculture & ornamentals · Fodder & pasture · Trees & agroforestry

## Important: how to use the ratings

The crop ratings are a **first screen**, compiled from the standard Jaetzold agro-ecological zoning together with KALRO and AFA guidance. They are not field survey data. Before any investment, lending or programme decision, verify them against the County Climate Risk Profiles, county CIDPs and local extension advice.

The CAIP site details come from the Ministry of Investments, Trade and Industry's March 2026 progress report, county government publications and news reports, cited row by row in `caip_sites.csv`. As of December 2025, 13 counties had not started their CAIPs; their rows say so.

## Greenhouse and controlled-environment crops

Greenhouses are rated as a separate layer, because a greenhouse changes where a crop can grow. In short:

- **Warm-season crops** (tomatoes, capsicum, cucumber, melons, chillies) do best in the upper and lower midland zones (UM, LM), roughly 900 to 2,000 m. Hot lowlands and arid counties need shade nets, cooling and reliable water.
- **Cool-season crops and flowers** (roses, carnations, lettuce, strawberries, button mushrooms) do best in the highland zones (LH, UH), roughly 1,800 to 2,700 m. Roses and carnations are not rated for hot lowland and arid counties.
- **Mushrooms** are grown in dark growing rooms, not glass greenhouses. Oyster and reishi tolerate warmth and suit every county. Button and shiitake need cool rooms, so they do best in the highlands and upper midlands (LH, UM) and need cooling elsewhere.
- **Other indoor systems** (microgreens, hydroponic fodder) and nurseries are possible in every county where water is reliable.

Greenhouse ratings are a first screen like the open-field ones. Water quality, power, market access and pest pressure decide viability on a given site.

## Connected projects

These projects read from this database:

| Project | How it uses the data |
|---|---|
| [VOFA business plans](https://github.com/joechoka/mofirms-website/tree/main/vofa-innovative-business-plans) | Each value-chain folder has a `CROP_SUITABILITY.md`, refreshed by `scripts/sync_crop_suitability.py` |
| MoFirms website (mofirm.co.ke) | A `/crop-suitability/` page that reads the JSON files live |
| [Muguga Agri-City](https://github.com/joechoka/Muguga-AgriCity-Market-and-Value-Chain-Project) | Supply-catchment screen for Kiambu and neighbouring counties |
| [MOFirms learning module](https://github.com/joechoka/MOFirms-Organic-Farming-Concepts-Learning-Module) | Crop-choice learning resource and exercise |
| Agricultural Credit Guarantee concept paper | County and value-chain targeting note |

## Regenerating the data files

```bash
python3 scripts/export_data.py
python3 scripts/greenhouse.py
```

## Author

Jackson Opati Echoka, agribusiness finance and risk specialist.
