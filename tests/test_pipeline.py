import sqlite3
import sys
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parents[1]
DB_PATH = BASE / 'data' / 'database' / 'hr.db'
CLEAN = BASE / 'data' / 'processed' / 'hr_cleaned.csv'
POWERBI = BASE / 'powerbi'
TABLES = BASE / 'reports' / 'tables'
DIMENSIONS = [('dim_department', 'department_key'), ('dim_job_role', 'job_role_key'), ('dim_age_group', 'age_group_key'),
              ('dim_salary_slab', 'salary_slab_key'), ('dim_tenure_band', 'tenure_band_key')]


def sql(query):
    conn = sqlite3.connect(DB_PATH)
    try:
        return pd.read_sql_query(query, conn)
    finally:
        conn.close()


def test_employee_ids_are_unique():
    assert pd.read_csv(CLEAN)['EmpID'].is_unique


def test_no_missing_values_after_cleaning():
    assert pd.read_csv(CLEAN).isna().sum().sum() == 0


def test_attrition_flag_matches_label():
    df = pd.read_csv(CLEAN)
    assert ((df['Attrition'] == 'Yes').astype(int) == df['Attrition_Flag']).all()


def test_values_are_in_valid_ranges():
    df = pd.read_csv(CLEAN)
    assert df['Age'].between(18, 65).all()
    assert (df['MonthlyIncome'] > 0).all()
    assert (df['YearsAtCompany'] <= df['TotalWorkingYears']).all()


def test_database_row_count_matches_clean_file():
    assert sql('SELECT COUNT(*) AS n FROM employees')['n'][0] == len(pd.read_csv(CLEAN))


def test_fact_table_has_one_row_per_employee():
    result = sql('SELECT COUNT(*) AS n, COUNT(DISTINCT EmpID) AS d FROM fact_employee').iloc[0]
    assert result['n'] == result['d'] == len(pd.read_csv(CLEAN))


def test_star_schema_has_no_orphan_keys():
    for table, key in DIMENSIONS:
        orphans = sql(f'SELECT COUNT(*) AS n FROM fact_employee f LEFT JOIN {table} d ON d.{key} = f.{key} WHERE d.{key} IS NULL')['n'][0]
        assert orphans == 0, table


def test_sql_and_python_attrition_rates_agree():
    kpi = pd.read_csv(TABLES / 'kpi_summary.csv').iloc[0]
    df = pd.read_csv(CLEAN)
    assert kpi['attrition_count'] == df['Attrition_Flag'].sum()
    assert abs(kpi['attrition_rate_pct'] - round(df['Attrition_Flag'].mean() * 100, 1)) < 0.05


def test_segment_leavers_add_up_to_total():
    total = int(pd.read_csv(CLEAN)['Attrition_Flag'].sum())
    for name in ['attrition_by_department', 'attrition_by_job_role', 'attrition_by_age_group', 'attrition_by_tenure_band']:
        assert pd.read_csv(TABLES / f'{name}.csv')['attrition_count'].sum() == total, name


def test_risk_scores_are_probabilities_for_every_employee():
    risk = pd.read_csv(TABLES / 'attrition_risk_scores.csv')
    assert len(risk) == len(pd.read_csv(CLEAN))
    assert risk['risk_score'].between(0, 1).all()


def test_risk_bands_rise_with_real_attrition():
    v = pd.read_csv(TABLES / 'risk_band_validation.csv').set_index('risk_band')['actual_attrition_rate_pct']
    assert v['Low'] < v['Medium'] < v['High']


def test_power_bi_files_match_the_database():
    assert len(pd.read_csv(POWERBI / 'fact_employee.csv')) == sql('SELECT COUNT(*) AS n FROM fact_employee')['n'][0]
    for name in ['dim_department', 'dim_job_role', 'dim_age_group', 'dim_salary_slab', 'dim_tenure_band', 'dim_risk_band', 'fact_attrition_risk', 'assumptions']:
        assert (POWERBI / f'{name}.csv').exists(), name


def test_excel_report_exists():
    assert (BASE / 'excel' / 'HR_Attrition_Excel.xlsx').exists()


def run_all():
    rows = []
    for name, func in sorted(globals().items()):
        if name.startswith('test_') and callable(func):
            try:
                func()
                rows.append([name, True, ''])
            except Exception as exc:
                rows.append([name, False, repr(exc)[:150]])
    return pd.DataFrame(rows, columns=['test', 'passed', 'message'])


if __name__ == '__main__':
    results = run_all()
    print(results.to_string(index=False))
    print(int(results['passed'].sum()), 'of', len(results), 'tests passed')
    sys.exit(0 if results['passed'].all() else 1)
