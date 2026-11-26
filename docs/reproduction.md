# Reproduce the catalog and checks

1. Clone this repository and use Python 3.10 or newer on a platform supported by the Tableau Hyper API.
2. Install `requirements.txt` in a virtual environment.
3. Run `python scripts/validate_workbook.py`.

The script opens the included TWBX, reads the primary Hyper extract in a temporary directory, and writes:

- `data/cable_catalog.csv`: 485 system-level records.
- `docs/evidence/validation.json`: package hash, verified totals and validation scope.

No credentials or live data download are required. The script does not change the workbook. Its relative paths work independently of the current working directory.

For visual editing, open the packaged workbook in Tableau and save a new copy. This repository preserves the final published artifact; it does not include the exploratory prototypes or a one-command recreation of every dashboard design step.
