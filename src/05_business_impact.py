import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))
import sqlite3
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from utils import DB_PATH, TABLE_DIR, save_fig, show

conn = sqlite3.connect(DB_PATH)
fact = pd.read_sql_query('SELECT * FROM fact_employee', conn)
assumptions = pd.read_sql_query('SELECT * FROM assumptions', conn).set_index('assumption')['value']
conn.close()
names = ['attrition_cost_summary', 'cost_by_job_role', 'cost_by_department', 'overtime_scenario', 'early_attrition_cost', 'risk_band_validation', 'attrition_risk_scores']
tables = {name: pd.read_csv(TABLE_DIR / f'{name}.csv') for name in names}
cost_pct = assumptions['replacement_cost_pct']
print('Replacement cost assumption: %.0f%% of annual salary' % (cost_pct * 100))
show(assumptions)

show(tables['attrition_cost_summary'].T)

role_cost = tables['cost_by_job_role'].sort_values('replacement_cost')
bars = plt.barh(role_cost['job_role'], role_cost['replacement_cost'] / 1000, color='indianred')
plt.bar_label(bars, fmt='%.0fk', padding=3)
plt.xlabel('Estimated replacement cost (thousands, currency units)')
plt.title('Estimated Cost of Attrition by Job Role')
save_fig('23_cost_by_job_role')
plt.close()

dept_cost = tables['cost_by_department'].sort_values('replacement_cost')
bars = plt.barh(dept_cost['department'], dept_cost['replacement_cost'] / 1000, color='steelblue')
plt.bar_label(bars, fmt='%.0fk', padding=3)
plt.xlabel('Estimated replacement cost (thousands, currency units)')
plt.title('Estimated Cost of Attrition by Department')
save_fig('24_cost_by_department')
plt.close()

scenario = tables['overtime_scenario'].iloc[0]
overtime = fact[fact['OverTime'] == 'Yes']
current = overtime['Attrition_Flag'].sum()
after = current - scenario['leavers_avoided']
bars = plt.bar(['Overtime leavers today', 'After closing %.0f%% of the gap' % (scenario['gap_closed_pct'] * 100)], [current, after], color=['indianred', 'seagreen'])
plt.bar_label(bars, fmt='%.0f', padding=3)
plt.ylabel('Leavers')
plt.title('Overtime Scenario: Leavers Avoided = %.0f, Estimated Saving = %s' % (scenario['leavers_avoided'], format(int(scenario['estimated_saving']), ',')))
save_fig('25_overtime_scenario')
plt.close()

gap = overtime['Attrition_Flag'].mean() - fact.loc[fact['OverTime'] == 'No', 'Attrition_Flag'].mean()
avg_salary = overtime.loc[overtime['Attrition_Flag'] == 1, 'AnnualIncome'].mean()
base = len(overtime) * gap * avg_salary
cost_levels = np.array([0.3, 0.5, 0.75, 1.0])
share_closed = np.array([0.25, 0.5, 0.75, 1.0])
sensitivity = pd.DataFrame(np.outer(cost_levels, share_closed) * base,
                           index=[f'{int(c * 100)}%' for c in cost_levels],
                           columns=[f'{int(s * 100)}%' for s in share_closed]).round(0)
sensitivity.index.name = 'replacement cost (% of salary)'
sensitivity.to_csv(TABLE_DIR / 'overtime_savings_sensitivity.csv')
sns.heatmap(sensitivity / 1000, annot=True, fmt='.0f', cmap='Greens')
plt.xlabel('Share of overtime attrition gap closed')
plt.title('Estimated Annual Saving (thousands) - Sensitivity')
save_fig('26_savings_sensitivity')
plt.close()

risk = tables['attrition_risk_scores'].merge(fact[['EmpID', 'AnnualIncome', 'Attrition_Flag']], on='EmpID')
band_rate = tables['risk_band_validation'].set_index('risk_band')['actual_attrition_rate_pct'] / 100
current_staff = risk[risk['Attrition_Flag'] == 0].copy()
current_staff['band_probability'] = current_staff['risk_band'].map(band_rate)
current_staff['expected_loss'] = current_staff['band_probability'] * current_staff['AnnualIncome'] * cost_pct

by_band = current_staff.groupby('risk_band').agg(employees=('EmpID', 'count'), expected_loss=('expected_loss', 'sum')).reindex(['Low', 'Medium', 'High'])
by_band['expected_loss_per_employee'] = by_band['expected_loss'] / by_band['employees']
by_band.round(0).to_csv(TABLE_DIR / 'expected_loss_by_band.csv')
show(by_band.round(0))

top10 = current_staff.sort_values('expected_loss', ascending=False).head(10)[['EmpID', 'JobRole', 'Department', 'MonthlyIncome', 'risk_score', 'risk_band', 'expected_loss']]
top10.round(2).to_csv(TABLE_DIR / 'expected_loss_top10.csv', index=False)
show(top10.round(2))

bars = plt.bar(by_band.index, by_band['expected_loss'] / 1000, color=['seagreen', 'goldenrod', 'indianred'])
plt.bar_label(bars, fmt='%.0fk', padding=3)
plt.ylabel('Expected loss (thousands, currency units)')
plt.title('Expected Attrition Cost of Current Employees by Risk Band')
save_fig('27_expected_loss_by_band')
plt.close()

cost_summary = tables['attrition_cost_summary'].iloc[0]
summary = pd.DataFrame([
    ['Leavers', int(cost_summary['leavers'])],
    ['Estimated replacement cost of leavers', int(cost_summary['estimated_replacement_cost'])],
    ['Replacement cost per leaver', int(cost_summary['estimated_replacement_cost'] / cost_summary['leavers'])],
    ['Overtime scenario: leavers avoided', float(scenario['leavers_avoided'])],
    ['Overtime scenario: estimated annual saving', int(scenario['estimated_saving'])],
    ['Expected cost of future attrition (current staff)', int(current_staff['expected_loss'].sum())],
    ['of which High-risk employees', int(by_band.loc['High', 'expected_loss'])],
], columns=['metric', 'value'])
summary.to_csv(TABLE_DIR / 'business_impact_summary.csv', index=False)
show(summary)
