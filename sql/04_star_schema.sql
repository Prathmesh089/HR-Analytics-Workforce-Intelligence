DROP TABLE IF EXISTS fact_employee;
DROP TABLE IF EXISTS dim_department;
DROP TABLE IF EXISTS dim_job_role;
DROP TABLE IF EXISTS dim_age_group;
DROP TABLE IF EXISTS dim_salary_slab;
DROP TABLE IF EXISTS dim_tenure_band;
DROP TABLE IF EXISTS dim_risk_band;
DROP TABLE IF EXISTS assumptions;

CREATE TABLE dim_department (department_key INTEGER PRIMARY KEY, department TEXT NOT NULL UNIQUE);
INSERT INTO dim_department (department) SELECT DISTINCT Department FROM employees ORDER BY Department;

CREATE TABLE dim_job_role (job_role_key INTEGER PRIMARY KEY, job_role TEXT NOT NULL UNIQUE);
INSERT INTO dim_job_role (job_role) SELECT DISTINCT JobRole FROM employees ORDER BY JobRole;

CREATE TABLE dim_age_group (age_group_key INTEGER PRIMARY KEY, age_group TEXT NOT NULL UNIQUE, sort_order INTEGER NOT NULL);
INSERT INTO dim_age_group VALUES (1, '18-25', 1), (2, '26-35', 2), (3, '36-45', 3), (4, '46-55', 4), (5, '55+', 5);

CREATE TABLE dim_salary_slab (salary_slab_key INTEGER PRIMARY KEY, salary_slab TEXT NOT NULL UNIQUE, sort_order INTEGER NOT NULL);
INSERT INTO dim_salary_slab VALUES (1, 'Upto 5k', 1), (2, '5k-10k', 2), (3, '10k-15k', 3), (4, '15k+', 4);

CREATE TABLE dim_tenure_band (tenure_band_key INTEGER PRIMARY KEY, tenure_band TEXT NOT NULL UNIQUE, sort_order INTEGER NOT NULL);
INSERT INTO dim_tenure_band VALUES (1, '0-1', 1), (2, '2-5', 2), (3, '6-10', 3), (4, '11-20', 4), (5, '20+', 5);

CREATE TABLE dim_risk_band (risk_band_key INTEGER PRIMARY KEY, risk_band TEXT NOT NULL UNIQUE, sort_order INTEGER NOT NULL);
INSERT INTO dim_risk_band VALUES (1, 'Low', 1), (2, 'Medium', 2), (3, 'High', 3);

CREATE TABLE fact_employee AS
SELECT e.EmpID,
       d.department_key, r.job_role_key, a.age_group_key, s.salary_slab_key, t.tenure_band_key,
       e.Age, e.Gender, e.MaritalStatus, e.EducationField, e.Education_Level, e.JobLevel,
       e.OverTime, e.BusinessTravel, e.DistanceFromHome, e.Distance_Band, e.StockOptionLevel,
       e.MonthlyIncome, e.MonthlyIncome * 12 AS AnnualIncome, e.PercentSalaryHike, e.PerformanceRating,
       e.TotalWorkingYears, e.YearsAtCompany, e.YearsInCurrentRole, e.YearsSinceLastPromotion, e.YearsWithCurrManager,
       e.NumCompaniesWorked, e.TrainingTimesLastYear,
       e.JobSatisfaction, e.Job_Satisfaction_Level, e.WorkLifeBalance, e.Work_Life_Balance_Level,
       e.Satisfaction_Score, e.Promotion_Wait_Band, e.Attrition, e.Attrition_Flag
FROM employees e
JOIN dim_department  d ON d.department  = e.Department
JOIN dim_job_role    r ON r.job_role    = e.JobRole
JOIN dim_age_group   a ON a.age_group   = e.AgeGroup
JOIN dim_salary_slab s ON s.salary_slab = e.SalarySlab
JOIN dim_tenure_band t ON t.tenure_band = e.Tenure_Band;

CREATE UNIQUE INDEX idx_fact_employee_empid ON fact_employee (EmpID);

CREATE TABLE assumptions (assumption TEXT PRIMARY KEY, value REAL NOT NULL, description TEXT);
INSERT INTO assumptions VALUES
    ('replacement_cost_pct', 0.50, 'Cost of replacing a leaver as a share of annual salary (recruiting, onboarding, lost productivity)'),
    ('overtime_gap_closed_pct', 0.50, 'Share of the overtime attrition gap closed in the retention scenario');
