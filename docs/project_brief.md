# Project Brief - Employee Attrition Analysis

## 1. Business context
Leadership knows the company loses employees but not **who** leaves, **why**, what it **costs**, or who might leave **next**. This project answers those four questions and delivers the reporting to act on them.

## 2. Objectives
1. Measure attrition and benchmark segments against the company average.
2. Identify the drivers (role, pay, tenure, overtime, travel, satisfaction) and separate real effects from noise.
3. Put a money value on attrition and on a retention scenario.
4. Identify current employees at highest risk of leaving.
5. Deliver: Excel report for HR managers, Power BI dashboard for leadership, executive deck, and a reproducible pipeline.

## 3. Stakeholders
| Stakeholder | Needs | Delivered through |
|---|---|---|
| HR leadership | Headline KPIs, drivers, recommendations | Executive deck, Power BI page 1-2 |
| Department heads | Their department's attrition and watch-list | Power BI page 3, Excel department filter |
| Finance | Cost estimate and assumptions they can change | Excel `Assumptions_Impact` sheet |
| Data / BI team | Reproducible, tested pipeline and model | SQL files, Python code, tests |

## 4. KPI definitions
| KPI | Definition | Current value |
|---|---|---|
| Headcount | Unique employees after cleaning | 1,413 |
| Attrition rate | Leavers / headcount | 16.2% |
| Early attrition % | Leavers with 2 years or less at the company / all leavers | 43.2% |
| Overtime multiplier | Attrition rate with overtime / without overtime | 3.0x |
| Estimated replacement cost | Annual salary of leavers x replacement-cost % (assumption) | 6,527,736 |
| High-risk employees | Current employees in the High model risk band | 17 |

## 5. Data
`HR_Analytics.csv`: 1,480 rows, 38 columns (one row per employee record). After cleaning: 1,413 employees. Dictionary in `data_dictionary.md`, cleaning rules in `cleaning_notes.md`.

## 6. Approach
Raw CSV -> **Python** cleaning and features -> **SQL** database (quality checks, analysis, star schema, business impact) -> **Python** charts, tests of significance and risk model -> **Excel** formula-driven report -> **Power BI** dashboard on the star schema. Automated tests prove that all outputs reconcile.

## 7. Deliverables
| Deliverable | Location |
|---|---|
| Cleaned data and database | `data/processed/`, `data/database/hr.db` |
| SQL (6 files) | `sql/` |
| Analysis code | `src/` |
| Automated tests (13) | `tests/` |
| Excel report (department filter, what-if sheet) | `excel/HR_Attrition_Excel.xlsx` |
| Power BI data model, DAX, theme, wireframe | `powerbi/` |
| Executive deck | `reports/HR_Attrition_Executive_Summary.pptx` |
| Findings and recommendations | `reports/insights_summary.md` |

## 8. Assumptions
Replacement cost = 50% of annual salary; overtime scenario closes 50% of the gap; currency is not stated in the file, so money values are in the file's currency units. See `decision_log.md`.

## 9. Limitations
- Observational data: results show association, not cause.
- The model finds about half of real leavers (recall 48%): use it to prioritise conversations, not to make decisions about individuals.
- One snapshot in time; no exit-interview, engagement-survey or manager data.

## 10. Success criteria
- Headcount **1,413**, leavers **229**, attrition rate **16.2%** identical in SQL, Python, Excel and Power BI.
- All automated tests pass.
- Every recommendation traces to a number in `reports/insights_summary.md`.
