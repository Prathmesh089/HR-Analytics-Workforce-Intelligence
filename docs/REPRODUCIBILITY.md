# Reproducibility and Handover

## Environment

- Python 3.10 or newer
- Dependencies listed in `requirements.txt`
- VS Code terminal using the project's `.venv`

## Windows PowerShell setup

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Run and validate

```powershell
python src/run_pipeline.py
python -m pytest -q
```

The pipeline executes six ordered scripts: cleaning, database creation and SQL analysis, EDA visualisations, statistical/model analysis, business-impact scenarios, and report exports. It rebuilds generated tables, figures, database and Excel output from the raw CSV.

## Expected validation snapshot

- 1,480 raw records
- 1,413 cleaned records
- 229 leavers
- 16.2% cleaned-sample attrition
- 13 automated tests passing

Model metrics may vary if dependencies or random seeds change. The scripts use fixed random seeds for the current model runs.

## Before publishing to GitHub

1. Review `git status` after running the pipeline; generated database, Excel, CSV and figure files may be modified.
2. Inspect generated outputs and compare them with the README and insights summary.
3. Do not commit virtual environments, caches, secrets or unrelated local files.
4. Ensure the Power BI PBIX has been refreshed against the current `powerbi/` exports before describing it as the final dashboard.
5. Keep the raw source file unchanged and document any replacement dataset or licence/provenance information.
