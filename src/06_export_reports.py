import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))
import sqlite3
import sys
import pandas as pd
from build_excel_report import build_workbook
from utils import BASE, DB_PATH, PROCESSED, EXCEL_DIR, POWERBI_DIR, TABLE_DIR, show

conn = sqlite3.connect(DB_PATH)
risk = pd.read_csv(TABLE_DIR / 'attrition_risk_scores.csv')
fact_keys = pd.read_sql_query('SELECT EmpID, Attrition_Flag, AnnualIncome FROM fact_employee', conn)
band_key = {'Low': 1, 'Medium': 2, 'High': 3}
fact_risk = risk[['EmpID', 'risk_score', 'risk_band']].merge(fact_keys, on='EmpID')
fact_risk['risk_band_key'] = fact_risk['risk_band'].map(band_key)
fact_risk = fact_risk[['EmpID', 'risk_score', 'risk_band_key', 'Attrition_Flag', 'AnnualIncome']]
fact_risk.to_sql('fact_attrition_risk', conn, if_exists='replace', index=False)
show(pd.read_sql_query('SELECT risk_band_key, COUNT(*) AS employees FROM fact_attrition_risk GROUP BY risk_band_key ORDER BY risk_band_key', conn))

model_tables = ['fact_employee', 'dim_department', 'dim_job_role', 'dim_age_group', 'dim_salary_slab', 'dim_tenure_band',
                'dim_risk_band', 'fact_attrition_risk', 'assumptions']
for table in model_tables:
    data = pd.read_sql_query(f'SELECT * FROM {table}', conn)
    data.to_csv(POWERBI_DIR / f'{table}.csv', index=False)
    print(f'{table}.csv', data.shape)
pd.read_sql_query('SELECT * FROM vw_attrition_by_segment', conn).to_csv(POWERBI_DIR / 'segment_summary.csv', index=False)
show(pd.read_sql_query('SELECT * FROM vw_kpi_summary', conn))
conn.close()

build_workbook(PROCESSED / 'hr_cleaned.csv', EXCEL_DIR / 'HR_Attrition_Excel.xlsx')
print('Excel workbook saved to', EXCEL_DIR / 'HR_Attrition_Excel.xlsx')

sys.path.append(str(BASE / 'tests'))
import test_pipeline
results = test_pipeline.run_all()
show(results)
assert results['passed'].all(), 'Some tests failed'
print(int(results['passed'].sum()), 'of', len(results), 'tests passed')
