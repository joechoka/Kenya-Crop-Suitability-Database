# Plugging other projects into this database

This repository is the single source of truth for county crop suitability and CAIP sites. Other projects, such as business plans, websites, dashboards and credit-targeting models, should **read from these links** rather than keep their own copies. A change made here then reaches all of them.

## Stable links

Each file below always serves the latest version on `main`:

| Data | Link |
|---|---|
| County profiles (JSON) | https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/json/counties.json |
| Crop profiles (JSON) | https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/json/crops.json |
| Version and codes (JSON) | https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/json/meta.json |
| CAIP sites (CSV) | https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/caip_sites.csv |
| Suitability grid (CSV) | https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/crop_suitability_matrix.csv |
| Suitability, one row per county and crop (CSV) | https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/crop_suitability_long.csv |
| Crop list (CSV) | https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/crop_list.csv |
| Greenhouse and controlled-environment crops (JSON) | https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/json/greenhouse.json |
| Greenhouse crops and AEZs (CSV) | https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/greenhouse_crops.csv |
| Greenhouse suitability grid (CSV) | https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/greenhouse_suitability_matrix.csv |

## What the JSON holds

`counties.json`: one entry per county:

```json
{
  "county": "Vihiga",
  "slug": "vihiga",
  "caip": { "ward": "...", "site": "Luanda_Railways_grounds", "site_identified": true, "value_chains": "...", "status_notes": "..." },
  "aez": { "zones": "UM, LM", "potential": "High potential" },
  "afa_edible_oil_project": false,
  "kalro_centre": "...",
  "crops": { "Suitable": ["Maize", "Soya", "..."], "Marginal": ["..."], "Irrigation only": [], "Controlled environment": ["..."] }
}
```

`crops.json`: one entry per crop, with its category and the counties under each rating.

## Using it

### Website (JavaScript)

```html
<select id="county"></select>
<ul id="crops"></ul>
<script>
const URL = "https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/json/counties.json";
fetch(URL).then(r => r.json()).then(counties => {
  const sel = document.getElementById("county");
  counties.forEach(c => sel.add(new Option(c.county, c.slug)));
  const show = () => {
    const c = counties.find(x => x.slug === sel.value);
    document.getElementById("crops").innerHTML =
      c.crops["Suitable"].map(name => `<li>${name}</li>`).join("");
  };
  sel.onchange = show; show();
});
</script>
```

### Python (business plans, models, analysis)

```python
import pandas as pd
BASE = "https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/"
grid = pd.read_csv(BASE + "crop_suitability_long.csv")
soya_counties = grid[(grid.crop == "Soya") & (grid.code == "S")].county.tolist()
```

### Excel

Data → Get Data → From Web, paste a CSV link above, then Load. Refresh pulls the latest version.

### Google Sheets

`=IMPORTDATA("https://raw.githubusercontent.com/joechoka/Kenya-Crop-Suitability-Database/main/data/caip_sites.csv")`

## Keeping it current

1. Edit `data/raw/caips_master.csv`.
2. Run `python3 scripts/export_data.py` and `python3 scripts/greenhouse.py` to rebuild every CSV and JSON file.
3. Commit and push. Every project reading the links above picks up the change.

The crop ratings are a first screen; see `docs/legend_and_sources.md` for method and caveats.
