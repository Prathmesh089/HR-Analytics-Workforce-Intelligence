# Data Dictionary

Source: `data/raw/HR_Analytics.csv` (1,480 rows, 38 columns). Cleaned table: `employees` in `data/database/hr.db` (1,413 rows).
Removed as constants: `EmployeeCount` (always 1), `StandardHours` (always 80), `Over18` (always Y).
Rating scales follow the standard IBM HR-attrition coding.

| Column | Description |
|---|---|
| EmpID | Unique employee ID (primary key) |
| Age | Age in years |
| AgeGroup | 18-25, 26-35, 36-45, 46-55, 55+ |
| Attrition | Yes = employee left the company |
| BusinessTravel | Non-Travel, Travel_Rarely or Travel_Frequently |
| DailyRate / HourlyRate / MonthlyRate | Pay-rate fields (not used for analysis; MonthlyIncome is the real salary) |
| Department | Sales, Research & Development or Human Resources |
| DistanceFromHome | Commute distance in km |
| Education | 1 Below College, 2 College, 3 Bachelor, 4 Master, 5 Doctor |
| EducationField | Field of study |
| EmployeeNumber | Secondary employee number |
| EnvironmentSatisfaction | 1 Low ... 4 Very High |
| Gender | Male / Female |
| JobInvolvement | 1 Low ... 4 Very High |
| JobLevel | 1 (junior) ... 5 (senior) |
| JobRole | Nine job roles |
| JobSatisfaction | 1 Low ... 4 Very High |
| MaritalStatus | Single / Married / Divorced |
| MonthlyIncome | Monthly salary |
| SalarySlab | Upto 5k, 5k-10k, 10k-15k, 15k+ |
| NumCompaniesWorked | Previous employers |
| OverTime | Yes / No |
| PercentSalaryHike | Last salary hike % |
| PerformanceRating | 3 Excellent, 4 Outstanding |
| RelationshipSatisfaction | 1 Low ... 4 Very High |
| StockOptionLevel | 0 (none) ... 3 |
| TotalWorkingYears | Career length |
| TrainingTimesLastYear | Training sessions last year |
| WorkLifeBalance | 1 Bad, 2 Good, 3 Better, 4 Best |
| YearsAtCompany | Tenure at this company |
| YearsInCurrentRole | Years in current role |
| YearsSinceLastPromotion | Years since last promotion |
| YearsWithCurrManager | Years with current manager |
| Attrition_Flag | Engineered: 1 if Attrition = Yes |
| Tenure_Band | Engineered: 0-1, 2-5, 6-10, 11-20, 20+ years at company |
| Distance_Band | Engineered: Near (1-5 km), Medium (6-15 km), Far (16+ km) |
| Education_Level | Engineered: label for Education |
| Job_Satisfaction_Level | Engineered: label for JobSatisfaction |
| Work_Life_Balance_Level | Engineered: label for WorkLifeBalance |
| Satisfaction_Score | Engineered: average of environment, job, relationship satisfaction and work-life balance |
| Promotion_Wait_Band | Engineered: 0-1 yrs, 2-4 yrs, 5+ yrs since last promotion |

## Star schema tables (Power BI)
| Table | Description |
|---|---|
| `fact_employee` | One row per employee with dimension keys, measures and attributes |
| `dim_department`, `dim_job_role` | Descriptive lists with surrogate keys |
| `dim_age_group`, `dim_salary_slab`, `dim_tenure_band`, `dim_risk_band` | Ordered lists with `sort_order` |
| `fact_attrition_risk` | Model risk score and band per employee (1:1 with the fact table) |
| `assumptions` | Business assumptions used by SQL, Excel and DAX |
