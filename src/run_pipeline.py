import os
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
STEPS = ['01_clean_data.py', '02_sql_database.py', '03_eda_visuals.py', '04_statistics_model.py', '05_business_impact.py', '06_export_reports.py']

env = dict(os.environ, MPLBACKEND='Agg')
for step in STEPS:
    print('Running', step, flush=True)
    subprocess.run([sys.executable, str(SRC / step)], check=True, env=env, cwd=str(SRC))
print('Pipeline finished')
