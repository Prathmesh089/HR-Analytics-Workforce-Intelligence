import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))
import sqlite3
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from utils import DB_PATH, TABLE_DIR, save_fig, show

conn = sqlite3.connect(DB_PATH)
df = pd.read_sql_query('SELECT * FROM employees', conn)
conn.close()
tables = {path.stem: pd.read_csv(path) for path in TABLE_DIR.glob('*.csv')}
company_rate = df['Attrition_Flag'].mean() * 100
print(df.shape, '| company attrition rate: %.1f%%' % company_rate)

def rate_chart(table, column, title, filename, horizontal=False):
    data = table.sort_values('attrition_rate_pct') if horizontal else table
    labels = data[column].astype(str)
    if horizontal:
        bars = plt.barh(labels, data['attrition_rate_pct'], color='indianred')
        plt.axvline(company_rate, ls='--', c='grey', label='Company average %.1f%%' % company_rate)
        plt.xlabel('Attrition rate (%)')
    else:
        bars = plt.bar(labels, data['attrition_rate_pct'], color='indianred')
        plt.axhline(company_rate, ls='--', c='grey', label='Company average %.1f%%' % company_rate)
        plt.ylabel('Attrition rate (%)')
    plt.bar_label(bars, fmt='%.1f%%', padding=3)
    plt.title(title)
    plt.legend()
    save_fig(filename)
    plt.close()

df['Attrition'].value_counts().plot(kind='pie', autopct='%1.1f%%', colors=['steelblue', 'indianred'], wedgeprops=dict(width=0.45), startangle=90)
plt.ylabel('')
plt.title('Employees who Stayed vs Left')
save_fig('01_attrition_overview')
plt.close()

rate_chart(tables['attrition_by_age_group'], 'AgeGroup', 'Attrition Rate by Age Group', '02_attrition_by_age_group')

rate_chart(tables['attrition_by_salary_slab'], 'SalarySlab', 'Attrition Rate by Salary Slab', '03_attrition_by_salary_slab')

rate_chart(tables['attrition_by_education_field'], 'EducationField', 'Attrition Rate by Education Field', '04_attrition_by_education_field', horizontal=True)

rate_chart(tables['attrition_by_job_role'], 'JobRole', 'Attrition Rate by Job Role', '05_attrition_by_job_role', horizontal=True)

pareto = tables['attrition_pareto']
fig, ax = plt.subplots()
ax.bar(pareto['JobRole'], pareto['attrition_count'], color='steelblue')
ax.set_ylabel('Leavers')
ax.tick_params(axis='x', rotation=40)
ax2 = ax.twinx()
ax2.plot(pareto['JobRole'], pareto['cumulative_share_pct'], color='firebrick', marker='o')
ax2.set_ylabel('Cumulative share of leavers (%)')
ax2.set_ylim(0, 105)
plt.title('Where the Leavers Come From (Pareto)')
save_fig('06_attrition_pareto')
plt.close()

rate_chart(tables['attrition_by_department'], 'Department', 'Attrition Rate by Department', '07_attrition_by_department', horizontal=True)

rate_chart(tables['attrition_by_tenure_band'], 'Tenure_Band', 'Attrition Rate by Years at Company', '08_attrition_by_tenure')

rate_chart(tables['attrition_by_promotion_wait'], 'Promotion_Wait_Band', 'Attrition Rate by Years Since Last Promotion', '09_attrition_by_promotion_wait')

rate_chart(tables['attrition_by_stock_option'], 'StockOptionLevel', 'Attrition Rate by Stock Option Level', '10_attrition_by_stock_option')

rate_chart(tables['attrition_by_overtime'], 'OverTime', 'Attrition Rate: Overtime vs No Overtime', '11_attrition_by_overtime')

rate_chart(tables['attrition_by_business_travel'], 'BusinessTravel', 'Attrition Rate by Business Travel', '12_attrition_by_business_travel')

rate_chart(tables['attrition_by_work_life_balance'], 'Work_Life_Balance_Level', 'Attrition Rate by Work-Life Balance', '13_attrition_by_work_life_balance')

rate_chart(tables['attrition_by_job_satisfaction'], 'Job_Satisfaction_Level', 'Attrition Rate by Job Satisfaction', '14_attrition_by_job_satisfaction')

rate_chart(tables['attrition_by_marital_status'], 'MaritalStatus', 'Attrition Rate by Marital Status', '15_attrition_by_marital_status')

sns.boxplot(data=df, x='Attrition', y='MonthlyIncome', palette=['steelblue', 'indianred'], hue='Attrition', legend=False)
plt.title('Monthly Income: Stayers vs Leavers')
save_fig('16_income_by_attrition')
plt.close()

sns.histplot(data=df, x='Age', hue='Attrition', multiple='stack', bins=20, palette=['steelblue', 'indianred'])
plt.title('Age Distribution: Stayers and Leavers')
save_fig('17_age_distribution')
plt.close()

matrix = tables['role_overtime_matrix'].pivot(index='JobRole', columns='OverTime', values='attrition_rate_pct')
sns.heatmap(matrix, annot=True, fmt='.1f', cmap='Reds')
plt.title('Attrition Rate (%) by Job Role and Overtime')
save_fig('18_role_overtime_heatmap')
plt.close()
