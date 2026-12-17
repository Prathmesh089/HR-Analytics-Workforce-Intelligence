import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))
import sqlite3
import pandas as pd
from utils import RAW, PROCESSED, DB_PATH, SQL_DIR, TABLE_DIR, run_named_queries, show

raw = pd.read_csv(RAW / 'HR_Analytics.csv')
df = pd.read_csv(PROCESSED / 'hr_cleaned.csv')

if DB_PATH.exists():
    DB_PATH.unlink()
conn = sqlite3.connect(DB_PATH)

raw.to_sql('stg_employees_raw', conn, index=False)
conn.executescript((SQL_DIR / '01_schema.sql').read_text())
df.to_sql('employees', conn, if_exists='append', index=False)
show(pd.read_sql_query('SELECT (SELECT COUNT(*) FROM stg_employees_raw) AS raw_rows, (SELECT COUNT(*) FROM employees) AS clean_rows', conn))

quality = run_named_queries(conn, SQL_DIR / '02_data_quality_checks.sql')
for name, table in quality.items():
    table.to_csv(TABLE_DIR / f'{name}.csv', index=False)
show(quality['dq_raw_staging'])

show(quality['dq_clean_validation'])

analysis = run_named_queries(conn, SQL_DIR / '03_business_analysis.sql')
for name, table in analysis.items():
    table.to_csv(TABLE_DIR / f'{name}.csv', index=False)
print(len(analysis), 'analysis queries saved to', TABLE_DIR)
show(analysis['kpi_summary'])

show(analysis['attrition_by_job_role'])

show(analysis['attrition_by_overtime'])

show(analysis['attrition_pareto'])

show(analysis['income_quartile_attrition'])

show(analysis['high_risk_segments'].head(8))

show(analysis['riskiest_role_per_department'])

show(analysis['leavers_vs_stayers'])

conn.executescript((SQL_DIR / '04_star_schema.sql').read_text())
names = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type = 'table' AND (name LIKE 'dim_%' OR name LIKE 'fact_%' OR name = 'assumptions') ORDER BY name", conn)['name']
counts = pd.DataFrame({'table': names, 'rows': [pd.read_sql_query(f'SELECT COUNT(*) AS n FROM {name}', conn).iloc[0, 0] for name in names]})
show(counts)
show(pd.read_sql_query('SELECT * FROM assumptions', conn))

impact = run_named_queries(conn, SQL_DIR / '05_business_impact.sql')
for name, table in impact.items():
    table.to_csv(TABLE_DIR / f'{name}.csv', index=False)
show(impact['attrition_cost_summary'])

show(impact['cost_by_job_role'])

show(impact['overtime_scenario'].T)

show(impact['early_attrition_cost'])

conn.executescript((SQL_DIR / '06_powerbi_views.sql').read_text())
show(pd.read_sql_query("SELECT name, type FROM sqlite_master WHERE type = 'view' ORDER BY name", conn))
show(pd.read_sql_query('SELECT * FROM vw_kpi_summary', conn))
conn.close()
