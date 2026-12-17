DROP VIEW IF EXISTS vw_employee_flat;
DROP VIEW IF EXISTS vw_attrition_by_segment;
DROP VIEW IF EXISTS vw_kpi_summary;

CREATE VIEW vw_employee_flat AS
SELECT f.EmpID, d.department AS Department, r.job_role AS JobRole, a.age_group AS AgeGroup,
       s.salary_slab AS SalarySlab, t.tenure_band AS Tenure_Band,
       f.Age, f.Gender, f.MaritalStatus, f.EducationField, f.Education_Level, f.JobLevel, f.OverTime, f.BusinessTravel,
       f.DistanceFromHome, f.Distance_Band, f.StockOptionLevel, f.MonthlyIncome, f.AnnualIncome, f.YearsAtCompany,
       f.YearsSinceLastPromotion, f.Job_Satisfaction_Level, f.Work_Life_Balance_Level, f.Satisfaction_Score,
       f.Promotion_Wait_Band, f.Attrition, f.Attrition_Flag
FROM fact_employee f
JOIN dim_department d ON d.department_key = f.department_key
JOIN dim_job_role r ON r.job_role_key = f.job_role_key
JOIN dim_age_group a ON a.age_group_key = f.age_group_key
JOIN dim_salary_slab s ON s.salary_slab_key = f.salary_slab_key
JOIN dim_tenure_band t ON t.tenure_band_key = f.tenure_band_key;

CREATE VIEW vw_attrition_by_segment AS
SELECT 'Department' AS segment_type, CAST(Department AS TEXT) AS segment, COUNT(*) AS headcount, SUM(Attrition_Flag) AS attrition_count, ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct FROM employees GROUP BY Department
UNION ALL
SELECT 'JobRole' AS segment_type, CAST(JobRole AS TEXT) AS segment, COUNT(*) AS headcount, SUM(Attrition_Flag) AS attrition_count, ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct FROM employees GROUP BY JobRole
UNION ALL
SELECT 'AgeGroup' AS segment_type, CAST(AgeGroup AS TEXT) AS segment, COUNT(*) AS headcount, SUM(Attrition_Flag) AS attrition_count, ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct FROM employees GROUP BY AgeGroup
UNION ALL
SELECT 'SalarySlab' AS segment_type, CAST(SalarySlab AS TEXT) AS segment, COUNT(*) AS headcount, SUM(Attrition_Flag) AS attrition_count, ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct FROM employees GROUP BY SalarySlab
UNION ALL
SELECT 'EducationField' AS segment_type, CAST(EducationField AS TEXT) AS segment, COUNT(*) AS headcount, SUM(Attrition_Flag) AS attrition_count, ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct FROM employees GROUP BY EducationField
UNION ALL
SELECT 'Tenure_Band' AS segment_type, CAST(Tenure_Band AS TEXT) AS segment, COUNT(*) AS headcount, SUM(Attrition_Flag) AS attrition_count, ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct FROM employees GROUP BY Tenure_Band
UNION ALL
SELECT 'OverTime' AS segment_type, CAST(OverTime AS TEXT) AS segment, COUNT(*) AS headcount, SUM(Attrition_Flag) AS attrition_count, ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct FROM employees GROUP BY OverTime
UNION ALL
SELECT 'BusinessTravel' AS segment_type, CAST(BusinessTravel AS TEXT) AS segment, COUNT(*) AS headcount, SUM(Attrition_Flag) AS attrition_count, ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct FROM employees GROUP BY BusinessTravel
UNION ALL
SELECT 'MaritalStatus' AS segment_type, CAST(MaritalStatus AS TEXT) AS segment, COUNT(*) AS headcount, SUM(Attrition_Flag) AS attrition_count, ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct FROM employees GROUP BY MaritalStatus
UNION ALL
SELECT 'Gender' AS segment_type, CAST(Gender AS TEXT) AS segment, COUNT(*) AS headcount, SUM(Attrition_Flag) AS attrition_count, ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct FROM employees GROUP BY Gender
UNION ALL
SELECT 'Job_Satisfaction_Level' AS segment_type, CAST(Job_Satisfaction_Level AS TEXT) AS segment, COUNT(*) AS headcount, SUM(Attrition_Flag) AS attrition_count, ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct FROM employees GROUP BY Job_Satisfaction_Level
UNION ALL
SELECT 'Work_Life_Balance_Level' AS segment_type, CAST(Work_Life_Balance_Level AS TEXT) AS segment, COUNT(*) AS headcount, SUM(Attrition_Flag) AS attrition_count, ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct FROM employees GROUP BY Work_Life_Balance_Level;

CREATE VIEW vw_kpi_summary AS
SELECT COUNT(*) AS total_employees,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct,
       ROUND(AVG(Age), 1) AS avg_age,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income,
       ROUND(AVG(YearsAtCompany), 1) AS avg_years_at_company
FROM fact_employee;
