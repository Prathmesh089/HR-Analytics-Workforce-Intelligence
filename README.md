# HR Analytics & Workforce Intelligence

**An end-to-end workforce analytics portfolio project using Python, SQL, Excel and Power BI.**

This project examines employee attrition patterns in a supplied HR sample dataset. It demonstrates a reproducible analytics workflow: data profiling, quality checks, cleaning, SQL analysis, statistical testing, exploratory visualisation, classification modelling, assumption-based cost scenarios, Excel reporting and Power BI dashboard development.

> **Data and decision-use note:** This is a portfolio analysis of a sample dataset, not live company HR data. The findings are descriptive associations, not proof of causes. Cost and retention-scenario values depend on explicit assumptions. Model scores are exploratory prioritisation signals only and must never be used to make employment decisions about individuals.

## Project snapshot

| Measure                                     | Result from the reproducible pipeline |
| ------------------------------------------- | ------------------------------------: |
| Raw records                                 |                                 1,480 |
| Records after documented cleaning           |                                 1,413 |
| Employees labelled as leavers               |                                   229 |
| Attrition rate in the cleaned sample        |                                 16.2% |
| Random Forest ROC AUC (held-out test split) |                                 0.817 |
| Random Forest recall (held-out test split)  |                                 0.478 |
| Cross-validated ROC AUC                     |                                 0.804 |
| Automated validation tests                  |                             13 passed |

These figures are reproducible outputs from the included data and scripts. See `reports/insights_summary.md` and `docs/QUALITY_AUDIT.md` for interpretation and caveats.

## Power BI Dashboard

The interactive dashboard presents key workforce KPIs and employee attrition patterns across different demographic and organisational segments.

![HR Analytics Dashboard](reports/figures/HR_Analytics_Dashboard.png)

_HR Analytics & Workforce Intelligence — Power BI dashboard._

## Business questions

- What is the overall attrition level in the cleaned sample?
- How do attrition rates vary by role, department, tenure, overtime, salary band and other recorded attributes?
- Which observed relationships are statistically detectable, and how large are they?
- What would replacement-cost estimates look like under clearly stated assumptions?
- Can a baseline model rank records by exploratory attrition risk without being treated as a decision-maker?

## Technology

- **Python:** pandas, NumPy, Matplotlib, Seaborn, SciPy, scikit-learn
- **SQL:** SQLite, data-quality queries, CTEs, window functions, star schema and reporting views
- **Reporting:** Microsoft Excel and Power BI
- **Quality:** pytest and reconciliation checks
- **Version control:** Git and GitHub

## Reproducible workflow

1. Profile and clean the raw CSV; document removed rows and engineered fields.
2. Build the SQLite database and run data-quality and business-analysis queries.
3. Generate exploratory charts and segment summaries.
4. Run statistical comparisons and evaluate baseline classification models.
5. Estimate business impact under configurable assumptions.
6. Export Power BI model tables and build the Excel workbook.
7. Run automated tests to check key reconciliations.

## Run in VS Code (Windows PowerShell)

Use Python 3.10 or newer.

```powershell
# Open the project folder in VS Code, then create an environment
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt

# Run the complete analytics pipeline
python src/run_pipeline.py

# Run the test suite independently
python -m pytest -q
```

If PowerShell blocks environment activation, use the Python interpreter from `.venv\Scripts\python.exe` directly or follow your organisation's PowerShell execution policy. The pipeline writes generated outputs into the project folders; review `git status` before committing regenerated files.

## Repository map

```text
HR-Analytics-Workforce-Intelligence/
├── data/
│   ├── raw/                 # supplied source CSV; retained unchanged
│   ├── processed/           # cleaned employee data
│   └── database/            # SQLite database
├── docs/                    # project brief, dictionary, decisions and audit notes
├── excel/                   # HR analysis workbook
├── powerbi/                 # Power BI files, exports, DAX and dashboard guide
├── reports/
│   ├── figures/             # analytical charts and dashboard screenshot
│   ├── tables/              # SQL, statistical and model outputs
│   └── ...                  # insights and executive presentation
├── sql/                     # schema, quality checks, analysis and views
├── src/                     # analytics pipeline stages and Excel builder
└── tests/                   # automated validation tests
```

## Key deliverables

- `excel/HR_Attrition_Excel.xlsx` — analysis workbook and assumption-driven reporting.
- `powerbi/HR_Analytics_Dashboard_Professional.pbix` — Power BI dashboard report.
- `powerbi/` — star-schema CSV exports, DAX measures, theme, model diagram, wireframe and dashboard build guide.
- `reports/HR_Attrition_Executive_Summary.pptx` — executive summary presentation.
- `reports/figures/HR_Analytics_Dashboard.png` — final dashboard screenshot.
- `reports/figures/` — charts generated by the Python pipeline.
- `reports/tables/` — detailed analytical outputs and model evaluation.

## Selected observations

- Overtime group attrition: **30.9%**; non-overtime group: **10.3%** in this cleaned sample.
- Sales Representatives show a **40.2%** segment attrition rate (33 of 82 records).
- Employees in the first-year tenure band show elevated attrition in the sample; see the segment tables for denominators.
- The Random Forest model achieved ROC AUC **0.817** and recall **0.478** on the held-out test split. AUC alone does not make it suitable for operational decisions.
- Estimated replacement cost is calculated using a **50% of annual salary** assumption. The overtime scenario additionally assumes a specified share of the observed rate gap can be closed; it is not a forecast or guaranteed saving.

## Limitations and responsible use

- The data is a static sample and may not represent any real organisation or current workforce.
- Cleaning removes exact duplicates, records with missing manager-tenure values and conflicting duplicate employee IDs. This changes the analysed population; consult `docs/cleaning_notes.md` before interpreting rates.
- Observational associations do not establish causation. For example, overtime may be related to role or workload differences.
- Model performance is exploratory and reflects this dataset's train/test split and cross-validation results. It may not generalise to another workforce or time period.
- Do not use model scores to hire, fire, promote, compensate, discipline or otherwise make decisions about employees. Any real HR use would require legal, privacy, fairness, security and domain review, as well as representative data and prospective validation.
- Financial outputs use assumption-based estimates. Validate all assumptions with HR and Finance before any business use.

## Suggested review order

1. `docs/project_brief.md`
2. `docs/data_dictionary.md` and `docs/cleaning_notes.md`
3. `reports/insights_summary.md`
4. `powerbi/dashboard_guide.md`
5. Source code in `src/` and SQL in `sql/`

---

**Portfolio project:** independently developed for demonstrating data analytics, reporting, and reproducible analysis skills.
