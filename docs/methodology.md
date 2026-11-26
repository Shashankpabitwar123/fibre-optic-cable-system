# Methodology and limitations

## Inventory and counting

The June 2021 snapshot contains 485 unique system records. Country coverage is the union of the catalog's pipe-delimited country/territory values: 183 distinct names. A system is counted once even when its route has multiple branches or vertices.

Two-country matching requires that both country names appear in the system's catalog metadata. Matching systems in the side panel follow the country filters; selecting a cable updates the details while preserving the other choices. The main system counter and the side-panel matching count can differ when a specific cable is selected.

Lengths, owners and service dates are listed source attributes. A system length includes the system as cataloged and is not a calculated distance between the two selected countries. A listed service date may have been planned when the snapshot was created; it is not a present-day operational-status assertion.

## Geometry

The extract separates system records, route vertices, geographic outlines and interface helper records. Only `Kind = System` contributes to catalog counts; helper rows must not be counted as systems. Original route geometry has 10,240 vertices, with additional wrap and geographic context records used for display.

The prepared coordinate convention converts X/Y to longitude/latitude with `longitude = X / 2 - 180` and `latitude = 82 - (285 - Y) / 2`. Country outlines use Natural Earth map units. Small-territory markers help locate places at world scale; a marker is not a surveyed boundary.

Routes and borders are approximate and unsuitable for navigation, engineering or legal boundary interpretation. Some small territories use inventory-based location fallbacks. Geographic names follow the historical source and do not imply a political position.

## Explanatory sections

Cable anatomy, request paths, bandwidth demand and disruption scenarios illustrate concepts. They do not simulate a real ISP route or measure current traffic, capacity utilization, latency or resilience. Modern source articles provide explanatory context without updating the June 2021 cable catalog.

## Verification scope

The included Python script reads the published package directly, validates its CRC/XML, reconciles unique systems and country coverage, checks route references and latitude ranges, and exports the catalog. These checks do not evaluate all Tableau calculations or prove rendered layout and interaction behavior. The author supplied the final published dashboard and preview.
