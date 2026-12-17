# Power BI Guide

Power BI Desktop is needed to author the `.pbix` (it cannot be generated from outside the app). Everything it needs is prepared, so building takes about 30 minutes.

## What is in this folder
| File | Purpose |
|---|---|
| `fact_employee.csv` | Fact table: one row per employee (1,413 rows) |
| `dim_department.csv`, `dim_job_role.csv`, `dim_age_group.csv`, `dim_salary_slab.csv`, `dim_tenure_band.csv`, `dim_risk_band.csv` | Dimension tables (age, salary, tenure and risk have `sort_order`) |
| `fact_attrition_risk.csv` | Model risk score and band per employee |
| `assumptions.csv` | Business assumptions (replacement cost %, scenario) |
| `segment_summary.csv` | Attrition rate for every segment (optional helper) |
| `measures.dax` | 25 DAX measures grouped by topic |
| `design/hr_theme.json` | Colour theme: View > Themes > Browse for themes |
| `design/dashboard_wireframe.png` | Layout of the three report pages |
| `design/data_model.png` | Relationship diagram |
| `original/HR_Analysis_project.pbix` | Your original dashboard (unchanged) |

## 1. Load
Home > Get data > Text/CSV. Load all CSV files above. In Power Query confirm numbers are numeric and `Attrition_Flag` is a whole number, then Close & Apply.

## 2. Model (see `design/data_model.png`)
Create relationships, each one-to-many with single direction from the dimension to the fact:
- `dim_department[department_key]` -> `fact_employee[department_key]`
- `dim_job_role[job_role_key]` -> `fact_employee[job_role_key]`
- `dim_age_group[age_group_key]` -> `fact_employee[age_group_key]`
- `dim_salary_slab[salary_slab_key]` -> `fact_employee[salary_slab_key]`
- `dim_tenure_band[tenure_band_key]` -> `fact_employee[tenure_band_key]`
- `fact_employee[EmpID]` 1 to 1 `fact_attrition_risk[EmpID]` (both directions)
- `dim_risk_band[risk_band_key]` -> `fact_attrition_risk[risk_band_key]`

Then set **Sort by column**: `age_group` by `sort_order`, `salary_slab` by `sort_order`, `tenure_band` by `sort_order`, `risk_band` by `sort_order`, `Job_Satisfaction_Level` by `JobSatisfaction`, `Work_Life_Balance_Level` by `WorkLifeBalance`.
Hide the key columns (right-click > Hide in report view) so report authors only see friendly fields.

## 3. Measures
Create a table called `_Measures` (Enter data, empty) and paste every line of `measures.dax` as a new measure there. Format: rates as percentage, costs as currency with no decimals.

## 4. Theme and pages
Apply `design/hr_theme.json`, then follow `design/dashboard_wireframe.png`.

**Page 1 - Overview**
- Cards: Total Employees, Attrition Count, Attrition Rate, Estimated Replacement Cost, Avg Monthly Income
- Column: Attrition Rate by `age_group`; Bar: Attrition Rate by `job_role` (add Company Attrition Rate as reference line); Column: Attrition Rate by `salary_slab`; Column: Attrition Rate by `tenure_band`
- Slicers: `department`, Gender, MaritalStatus, OverTime

**Page 2 - Drivers and cost**
- Bars: Attrition Rate by OverTime, BusinessTravel, StockOptionLevel, Job_Satisfaction_Level, Work_Life_Balance_Level
- Matrix: `job_role` x OverTime with Attrition Rate and conditional-format background
- Cards: OverTime Multiplier, Early Attrition %
- Bar: Estimated Replacement Cost by `job_role`
- Tooltip page (optional): headcount, leavers, Attrition vs Company

**Page 3 - Retention watch-list**
- Cards: High Risk Employees, Medium Risk Employees, Salary at Risk
- Table: EmpID, job_role, Department, MonthlyIncome, risk_score, risk_band (filters: Attrition_Flag = 0, risk_band = High; sort by risk_score)
- Column: employees by `risk_band`
- Set this page as drill-through target from `job_role`.

## 5. Polish checklist
- Titles on every visual, consistent number formats, tab order set, alt text on charts.
- Bookmarks: "All employees" and "High risk only"; Selection pane names tidy.
- Optional: row-level security so a department head only sees their department.
- Save as `HR_Attrition_Dashboard.pbix`, publish to the Power BI service and set a scheduled refresh if the source CSVs live on a shared drive.

## Reconciliation
Total Employees must show **1,413** and Attrition Rate **16.2%** (compare with `reports/tables/kpi_summary.csv`). Your original dashboard shows 1,416 because 3 employees are counted twice (see `docs/cleaning_notes.md`).
