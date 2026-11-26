# Cable catalog

`cable_catalog.csv` is exported from the final packaged Tableau workbook, not from a current cable inventory.

| Field | Meaning |
|---|---|
| System ID | Source identifier for a cable system |
| Cable | Listed cable name |
| Countries | Pipe-delimited historical country/territory names, including leading/trailing separators |
| Length text | Source display length |
| Length km | Numeric system length where provided |
| Landing places | Listed landing locations, separated by middle dots |
| Owners | Listed owners in the historical inventory |
| Date listed | Listed service date, including planned dates in the snapshot |

Blank values mean the field was not provided in the prepared catalog. Do not infer live operating status from these records. Credit TeleGeography and observe the source's CC BY-NC-SA 3.0 terms; see `../docs/sources.md`.
