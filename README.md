# How undersea cables connect the world’s internet

**An interactive Tableau project exploring 485 submarine cable systems and the infrastructure behind an internet connection.**

Wi-Fi makes the internet feel wireless. This dashboard looks at what happens beyond the device: cables crossing oceans, protective layers around optical fibers, the journey of a video request, and what happens when a cable breaks.

**[Explore the live Tableau dashboard](https://public.tableau.com/app/profile/shashank.pabitwar/viz/FIBREOPTICCABLESYSTEM/Howunderseacablesconnecttheworldsinternet)** · **[Download the editable workbook](https://github.com/Shashankpabitwar123/fibre-optic-cable-system/raw/refs/heads/main/tableau/Fibre_Optic_Cable_System.twbx)**

[![The cable explorer: world map, country filters and a selectable list of cable systems](docs/images/cable-map.png)](https://public.tableau.com/app/profile/shashank.pabitwar/viz/FIBREOPTICCABLESYSTEM/Howunderseacablesconnecttheworldsinternet)

*Map-section preview supplied with the final dashboard. Open the live version to explore the full story.*

## What you can explore

- **The cables connecting us.** Choose a country, a second country or a cable system. Browse the matching systems, focus the map, and inspect system length, landing locations, listed owners and service dates.
- **Inside an ocean cable.** Explore the materials and protective layers around optical fibers.
- **A request across the water.** Follow the request and response, comparing an overseas server with a nearby cached copy.
- **Capacity and cable breaks.** Use illustrative scenarios to explore demand, available capacity and alternative paths.
- **Tonga and the history of ocean cables.** Read the recovery story and follow links to original sources.

Country outlines and small-territory markers make locations easier to find. A cable keeps its own map color when selected, with other routes muted. The matching-systems list remains available when inspecting a cable. Long information lists include complete hover details.

## How the project came together

### 1. Start with a historical inventory

The map uses the **June 2021 cable inventory** credited to TeleGeography through the archived source listed in [Sources and attribution](docs/sources.md). The packaged catalog contains **485 systems**, **183 countries and territories**, and **10,240 route vertices**. Natural Earth boundaries provide geographic context.

### 2. Make the geography usable

Cable routes, landing metadata and country outlines support combined filters, padded map framing and a readable details panel. Display geometry is approximate. A shared system can have branches, so a match between two countries does not establish a dedicated point-to-point connection.

### 3. Build the explanatory story

The native Tableau dashboard combines the cable explorer with interactive explanations of cable materials, request paths, capacity and disruption. These teaching scenarios are separate from the historical inventory: they are not measurements of live internet traffic.

### 4. Check and publish the final workbook

The workbook in this repository was downloaded from the final Tableau Public publication on **November 26, 2026**. It includes its Hyper extracts and packaged assets. The validation script checks package integrity, unique system IDs, catalog totals and route references, then exports the catalog to CSV.

[View the validation results](docs/evidence/validation.json) · [Read the methodology and limitations](docs/methodology.md)

## Tools and files

| Tool | Role |
|---|---|
| Tableau Desktop / Tableau Public | Native dashboard, calculated fields, parameter actions, map exploration and publication |
| Python and Tableau Hyper API | Extract inspection, catalog export and repeatable data checks |
| Natural Earth | Country-boundary context |

| Folder | Contents |
|---|---|
| `tableau/` | Final editable packaged workbook and opening instructions |
| `data/` | Exported cable catalog and source manifest |
| `docs/` | Preview, methodology, source credits and validation evidence |
| `scripts/` | Workbook validation and catalog export |

## Run the checks

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/validate_workbook.py
```

This reproduces the catalog export and data checks from the included workbook. It does not rebuild the dashboard from scratch or automate Tableau rendering. See the [reproduction guide](docs/reproduction.md).

**Historical inventory, not a live cable-status service.** Planned systems and historical names are retained as recorded in the source. Third-party data and references retain their own licenses; see [Sources and attribution](docs/sources.md).

**Built by Shashank Pabitwar.**
