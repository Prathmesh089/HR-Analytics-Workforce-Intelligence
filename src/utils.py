import re
import sqlite3
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE = Path(__file__).resolve().parents[1]
RAW = BASE / 'data' / 'raw'
PROCESSED = BASE / 'data' / 'processed'
DB_PATH = BASE / 'data' / 'database' / 'hr.db'
SQL_DIR = BASE / 'sql'
FIG_DIR = BASE / 'reports' / 'figures'
TABLE_DIR = BASE / 'reports' / 'tables'
EXCEL_DIR = BASE / 'excel'
POWERBI_DIR = BASE / 'powerbi'

for folder in (PROCESSED, DB_PATH.parent, FIG_DIR, TABLE_DIR, EXCEL_DIR, POWERBI_DIR):
    folder.mkdir(parents=True, exist_ok=True)

sns.set_theme(style='whitegrid')
plt.rcParams['figure.figsize'] = (10, 5)


def show(obj):
    if isinstance(obj, (pd.DataFrame, pd.Series)):
        print(obj.to_string())
    else:
        print(obj)


def save_fig(name):
    plt.tight_layout()
    plt.savefig(FIG_DIR / f'{name}.png', dpi=150, bbox_inches='tight')


def load_named_queries(path):
    text = Path(path).read_text()
    parts = re.split(r'^-- name:\s*(\w+)\s*$', text, flags=re.M)
    return {parts[i]: parts[i + 1].strip() for i in range(1, len(parts), 2)}


def run_named_queries(conn, path):
    return {name: pd.read_sql_query(sql, conn) for name, sql in load_named_queries(path).items()}
