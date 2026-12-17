-- name: attrition_cost_summary
SELECT COUNT(*) AS leavers,
       ROUND(SUM(AnnualIncome), 0) AS leavers_annual_salary,
       ROUND(AVG(AnnualIncome), 0) AS avg_leaver_annual_salary,
       ROUND(SUM(AnnualIncome) * (SELECT value FROM assumptions WHERE assumption = 'replacement_cost_pct'), 0) AS estimated_replacement_cost,
       ROUND(100.0 * SUM(AnnualIncome) / (SELECT SUM(AnnualIncome) FROM fact_employee), 1) AS leaver_salary_pct_of_payroll
FROM fact_employee
WHERE Attrition_Flag = 1;

-- name: cost_by_job_role
WITH role_cost AS (
    SELECT r.job_role,
           COUNT(*) AS headcount,
           SUM(f.Attrition_Flag) AS leavers,
           SUM(CASE WHEN f.Attrition_Flag = 1 THEN f.AnnualIncome ELSE 0 END) AS leavers_annual_salary
    FROM fact_employee f
    JOIN dim_job_role r ON r.job_role_key = f.job_role_key
    GROUP BY r.job_role
)
SELECT job_role, headcount, leavers,
       ROUND(100.0 * leavers / headcount, 1) AS attrition_rate_pct,
       ROUND(leavers_annual_salary * (SELECT value FROM assumptions WHERE assumption = 'replacement_cost_pct'), 0) AS replacement_cost,
       ROUND(100.0 * leavers_annual_salary / SUM(leavers_annual_salary) OVER (), 1) AS share_of_cost_pct
FROM role_cost
ORDER BY replacement_cost DESC;

-- name: cost_by_department
WITH dept_cost AS (
    SELECT d.department,
           COUNT(*) AS headcount,
           SUM(f.Attrition_Flag) AS leavers,
           SUM(CASE WHEN f.Attrition_Flag = 1 THEN f.AnnualIncome ELSE 0 END) AS leavers_annual_salary
    FROM fact_employee f
    JOIN dim_department d ON d.department_key = f.department_key
    GROUP BY d.department
)
SELECT department, headcount, leavers,
       ROUND(100.0 * leavers / headcount, 1) AS attrition_rate_pct,
       ROUND(leavers_annual_salary * (SELECT value FROM assumptions WHERE assumption = 'replacement_cost_pct'), 0) AS replacement_cost
FROM dept_cost
ORDER BY replacement_cost DESC;

-- name: overtime_scenario
WITH ot AS (
    SELECT OverTime,
           COUNT(*) AS headcount,
           SUM(Attrition_Flag) AS leavers,
           1.0 * SUM(Attrition_Flag) / COUNT(*) AS rate,
           AVG(CASE WHEN Attrition_Flag = 1 THEN AnnualIncome END) AS avg_leaver_salary
    FROM fact_employee
    GROUP BY OverTime
),
p AS (
    SELECT (SELECT value FROM assumptions WHERE assumption = 'replacement_cost_pct') AS cost_pct,
           (SELECT value FROM assumptions WHERE assumption = 'overtime_gap_closed_pct') AS gap_closed
)
SELECT ot_yes.headcount AS overtime_headcount,
       ROUND(100 * ot_yes.rate, 1) AS overtime_attrition_pct,
       ROUND(100 * ot_no.rate, 1) AS no_overtime_attrition_pct,
       ROUND(ot_yes.avg_leaver_salary, 0) AS avg_overtime_leaver_salary,
       p.cost_pct AS replacement_cost_pct,
       p.gap_closed AS gap_closed_pct,
       ROUND(ot_yes.headcount * (ot_yes.rate - ot_no.rate) * p.gap_closed, 1) AS leavers_avoided,
       ROUND(ot_yes.headcount * (ot_yes.rate - ot_no.rate) * p.gap_closed * ot_yes.avg_leaver_salary * p.cost_pct, 0) AS estimated_saving
FROM ot ot_yes
JOIN ot ot_no ON ot_yes.OverTime = 'Yes' AND ot_no.OverTime = 'No'
CROSS JOIN p;

-- name: early_attrition_cost
SELECT CASE WHEN YearsAtCompany <= 2 THEN 'Left within 2 years' ELSE 'Left after 2+ years' END AS leaver_group,
       COUNT(*) AS leavers,
       ROUND(SUM(AnnualIncome) * (SELECT value FROM assumptions WHERE assumption = 'replacement_cost_pct'), 0) AS replacement_cost,
       ROUND(100.0 * SUM(AnnualIncome) / SUM(SUM(AnnualIncome)) OVER (), 1) AS share_of_cost_pct
FROM fact_employee
WHERE Attrition_Flag = 1
GROUP BY leaver_group
ORDER BY leavers DESC;
