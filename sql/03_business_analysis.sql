-- name: kpi_summary
SELECT COUNT(*) AS total_employees,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct,
       ROUND(AVG(Age), 1) AS avg_age,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income,
       ROUND(AVG(YearsAtCompany), 1) AS avg_years_at_company,
       ROUND(AVG(CASE WHEN Attrition_Flag = 1 THEN YearsAtCompany END), 1) AS avg_tenure_of_leavers
FROM employees;

-- name: attrition_by_department
SELECT Department AS Department,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY Department
ORDER BY attrition_rate_pct DESC;

-- name: attrition_by_job_role
SELECT JobRole AS JobRole,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY JobRole
ORDER BY attrition_rate_pct DESC;

-- name: attrition_by_age_group
SELECT AgeGroup AS AgeGroup,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY AgeGroup
ORDER BY AgeGroup;

-- name: attrition_by_salary_slab
SELECT SalarySlab AS SalarySlab,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY SalarySlab
ORDER BY CASE SalarySlab WHEN 'Upto 5k' THEN 1 WHEN '5k-10k' THEN 2 WHEN '10k-15k' THEN 3 ELSE 4 END;

-- name: attrition_by_education_field
SELECT EducationField AS EducationField,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY EducationField
ORDER BY attrition_rate_pct DESC;

-- name: attrition_by_tenure_band
SELECT Tenure_Band AS Tenure_Band,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY Tenure_Band
ORDER BY CASE Tenure_Band WHEN '0-1' THEN 1 WHEN '2-5' THEN 2 WHEN '6-10' THEN 3 WHEN '11-20' THEN 4 ELSE 5 END;

-- name: attrition_by_overtime
SELECT OverTime AS OverTime,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY OverTime
ORDER BY attrition_rate_pct DESC;

-- name: attrition_by_business_travel
SELECT BusinessTravel AS BusinessTravel,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY BusinessTravel
ORDER BY attrition_rate_pct DESC;

-- name: attrition_by_marital_status
SELECT MaritalStatus AS MaritalStatus,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY MaritalStatus
ORDER BY attrition_rate_pct DESC;

-- name: attrition_by_gender
SELECT Gender AS Gender,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY Gender
ORDER BY attrition_rate_pct DESC;

-- name: attrition_by_job_satisfaction
SELECT Job_Satisfaction_Level AS Job_Satisfaction_Level,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY Job_Satisfaction_Level
ORDER BY MIN(JobSatisfaction);

-- name: attrition_by_work_life_balance
SELECT Work_Life_Balance_Level AS Work_Life_Balance_Level,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY Work_Life_Balance_Level
ORDER BY MIN(WorkLifeBalance);

-- name: attrition_by_stock_option
SELECT StockOptionLevel AS StockOptionLevel,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY StockOptionLevel
ORDER BY StockOptionLevel;

-- name: attrition_by_job_level
SELECT JobLevel AS JobLevel,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY JobLevel
ORDER BY JobLevel;

-- name: attrition_by_distance_band
SELECT Distance_Band AS Distance_Band,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY Distance_Band
ORDER BY CASE Distance_Band WHEN 'Near (1-5 km)' THEN 1 WHEN 'Medium (6-15 km)' THEN 2 ELSE 3 END;

-- name: attrition_by_promotion_wait
SELECT Promotion_Wait_Band AS Promotion_Wait_Band,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * SUM(Attrition_Flag) / COUNT(*), 1) AS attrition_rate_pct,
       ROUND(100.0 * SUM(Attrition_Flag) / SUM(SUM(Attrition_Flag)) OVER (), 1) AS share_of_attrition_pct,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income
FROM employees
GROUP BY Promotion_Wait_Band
ORDER BY CASE Promotion_Wait_Band WHEN '0-1 yrs' THEN 1 WHEN '2-4 yrs' THEN 2 ELSE 3 END;

-- name: income_quartile_attrition
WITH ranked AS (
    SELECT *, NTILE(4) OVER (ORDER BY MonthlyIncome) AS income_quartile
    FROM employees
)
SELECT income_quartile,
       MIN(MonthlyIncome) AS min_income,
       MAX(MonthlyIncome) AS max_income,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct
FROM ranked
GROUP BY income_quartile
ORDER BY income_quartile;

-- name: role_overtime_matrix
SELECT JobRole,
       OverTime,
       COUNT(*) AS headcount,
       SUM(Attrition_Flag) AS attrition_count,
       ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct
FROM employees
GROUP BY JobRole, OverTime
ORDER BY JobRole, OverTime;

-- name: high_risk_segments
WITH segments AS (
    SELECT Department, JobRole, OverTime,
           COUNT(*) AS headcount,
           SUM(Attrition_Flag) AS attrition_count,
           ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct
    FROM employees
    GROUP BY Department, JobRole, OverTime
)
SELECT *, RANK() OVER (ORDER BY attrition_rate_pct DESC) AS risk_rank
FROM segments
WHERE headcount >= 20
ORDER BY risk_rank;

-- name: attrition_pareto
WITH by_role AS (
    SELECT JobRole, SUM(Attrition_Flag) AS attrition_count FROM employees GROUP BY JobRole
)
SELECT RANK() OVER (ORDER BY attrition_count DESC) AS rank_no,
       JobRole,
       attrition_count,
       ROUND(100.0 * SUM(attrition_count) OVER (ORDER BY attrition_count DESC) / SUM(attrition_count) OVER (), 1) AS cumulative_share_pct
FROM by_role
ORDER BY rank_no;

-- name: riskiest_role_per_department
WITH role_rates AS (
    SELECT Department, JobRole, COUNT(*) AS headcount,
           ROUND(100.0 * AVG(Attrition_Flag), 1) AS attrition_rate_pct
    FROM employees
    GROUP BY Department, JobRole
),
ranked AS (
    SELECT *, RANK() OVER (PARTITION BY Department ORDER BY attrition_rate_pct DESC) AS rnk
    FROM role_rates
)
SELECT Department, JobRole, headcount, attrition_rate_pct
FROM ranked
WHERE rnk = 1
ORDER BY Department;

-- name: leavers_vs_stayers
SELECT Attrition,
       COUNT(*) AS headcount,
       ROUND(AVG(Age), 1) AS avg_age,
       ROUND(AVG(MonthlyIncome), 0) AS avg_monthly_income,
       ROUND(AVG(YearsAtCompany), 1) AS avg_years_at_company,
       ROUND(AVG(YearsSinceLastPromotion), 1) AS avg_years_since_promotion,
       ROUND(AVG(DistanceFromHome), 1) AS avg_distance_km,
       ROUND(AVG(Satisfaction_Score), 2) AS avg_satisfaction_score,
       ROUND(100.0 * AVG(CASE WHEN OverTime = 'Yes' THEN 1.0 ELSE 0 END), 1) AS overtime_pct
FROM employees
GROUP BY Attrition;

-- name: early_attrition
SELECT CASE WHEN YearsAtCompany <= 2 THEN 'Left within 2 years' ELSE 'Left after 2+ years' END AS leaver_group,
       COUNT(*) AS leavers,
       ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS share_of_leavers_pct
FROM employees
WHERE Attrition_Flag = 1
GROUP BY leaver_group
ORDER BY leavers DESC;
