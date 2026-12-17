-- name: dq_raw_staging
SELECT 'Total raw rows' AS check_name, COUNT(*) AS issue_count, 'Rows in the raw CSV' AS note FROM stg_employees_raw
UNION ALL
SELECT 'Duplicate EmpID values', COUNT(*) - COUNT(DISTINCT EmpID), 'Same employee ID appears more than once' FROM stg_employees_raw
UNION ALL
SELECT 'Exact duplicate rows', COUNT(*) - (SELECT COUNT(*) FROM (SELECT DISTINCT * FROM stg_employees_raw)), 'Identical rows repeated' FROM stg_employees_raw
UNION ALL
SELECT 'Missing YearsWithCurrManager', SUM(YearsWithCurrManager IS NULL), 'Blank values' FROM stg_employees_raw
UNION ALL
SELECT 'Inconsistent BusinessTravel label', SUM(BusinessTravel = 'TravelRarely'), 'TravelRarely should be Travel_Rarely' FROM stg_employees_raw
UNION ALL
SELECT 'Constant columns (EmployeeCount, StandardHours, Over18)', (COUNT(DISTINCT EmployeeCount) = 1) + (COUNT(DISTINCT StandardHours) = 1) + (COUNT(DISTINCT Over18) = 1), 'Single-value columns carry no information' FROM stg_employees_raw;

-- name: dq_clean_validation
SELECT 'Total clean rows' AS check_name, COUNT(*) AS issue_count, 'Rows in employees table' AS note FROM employees
UNION ALL
SELECT 'Duplicate EmpID values', COUNT(*) - COUNT(DISTINCT EmpID), 'Should be 0' FROM employees
UNION ALL
SELECT 'Missing YearsWithCurrManager', SUM(YearsWithCurrManager IS NULL), 'Should be 0' FROM employees
UNION ALL
SELECT 'Years at company > total working years', SUM(YearsAtCompany > TotalWorkingYears), 'Impossible: should be 0' FROM employees
UNION ALL
SELECT 'Years in role > years at company', SUM(YearsInCurrentRole > YearsAtCompany), 'Impossible: should be 0' FROM employees
UNION ALL
SELECT 'Years since promotion > years at company', SUM(YearsSinceLastPromotion > YearsAtCompany), 'Impossible: should be 0' FROM employees
UNION ALL
SELECT 'Years with manager > years at company', SUM(YearsWithCurrManager > YearsAtCompany), 'Possible data-entry issue' FROM employees
UNION ALL
SELECT 'Age group does not match age', SUM(AgeGroup <> CASE WHEN Age <= 25 THEN '18-25' WHEN Age <= 35 THEN '26-35' WHEN Age <= 45 THEN '36-45' WHEN Age <= 55 THEN '46-55' ELSE '55+' END), 'Should be 0' FROM employees
UNION ALL
SELECT 'Salary slab does not match income', SUM(SalarySlab <> CASE WHEN MonthlyIncome <= 5000 THEN 'Upto 5k' WHEN MonthlyIncome <= 10000 THEN '5k-10k' WHEN MonthlyIncome <= 15000 THEN '10k-15k' ELSE '15k+' END), 'Should be 0' FROM employees
UNION ALL
SELECT 'Attrition flag does not match label', SUM(Attrition_Flag <> (Attrition = 'Yes')), 'Should be 0' FROM employees;
