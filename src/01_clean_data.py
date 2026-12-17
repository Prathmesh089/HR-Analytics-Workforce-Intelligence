import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))
import numpy as np
import pandas as pd
from utils import RAW, PROCESSED, TABLE_DIR, show

raw = pd.read_csv(RAW / 'HR_Analytics.csv')
print('Rows, columns:', raw.shape)
show(raw.head())

profile = pd.DataFrame({'dtype': raw.dtypes.astype(str), 'nulls': raw.isna().sum(), 'unique': raw.nunique()})
show(profile)

issues = pd.DataFrame({
    'check': ['Exact duplicate rows', 'Duplicate EmpID values', 'Missing YearsWithCurrManager', "Typo label 'TravelRarely'", 'Constant columns'],
    'count': [raw.duplicated().sum(), raw['EmpID'].duplicated().sum(), raw['YearsWithCurrManager'].isna().sum(), (raw['BusinessTravel'] == 'TravelRarely').sum(), int((raw.nunique() == 1).sum())],
})
show(issues)
print('Constant columns:', list(raw.columns[raw.nunique() == 1]))

df = raw.copy()
log = [('Raw rows', len(df))]

df['BusinessTravel'] = df['BusinessTravel'].replace('TravelRarely', 'Travel_Rarely')

before = len(df)
df = df.drop_duplicates()
log.append(('Removed exact duplicate rows', before - len(df)))

before = len(df)
df = df.dropna(subset=['YearsWithCurrManager'])
log.append(('Removed rows missing YearsWithCurrManager', before - len(df)))
df['YearsWithCurrManager'] = df['YearsWithCurrManager'].astype(int)

before = len(df)
df = df.drop_duplicates(subset='EmpID', keep='first')
log.append(('Removed conflicting duplicate EmpID rows (kept first)', before - len(df)))

df = df.drop(columns=['EmployeeCount', 'StandardHours', 'Over18'])
log.append(('Clean rows', len(df)))

cleaning_log = pd.DataFrame(log, columns=['step', 'rows'])
cleaning_log.to_csv(TABLE_DIR / 'cleaning_log.csv', index=False)
show(cleaning_log)
print('Duplicate EmpID after cleaning:', df['EmpID'].duplicated().sum())

age_check = pd.cut(df['Age'], bins=[17, 25, 35, 45, 55, 100], labels=['18-25', '26-35', '36-45', '46-55', '55+']).astype(str)
slab_check = pd.cut(df['MonthlyIncome'], bins=[0, 5000, 10000, 15000, 10**9], labels=['Upto 5k', '5k-10k', '10k-15k', '15k+']).astype(str)
print('AgeGroup mismatches:', (age_check != df['AgeGroup']).sum())
print('SalarySlab mismatches:', (slab_check != df['SalarySlab']).sum())

removed = raw[raw['YearsWithCurrManager'].isna()].drop_duplicates()
print('Attrition rate of removed rows: %.1f%%' % ((removed['Attrition'] == 'Yes').mean() * 100))
print('Attrition rate of kept rows   : %.1f%%' % ((df['Attrition'] == 'Yes').mean() * 100))

df['Attrition_Flag'] = (df['Attrition'] == 'Yes').astype(int)
df['Tenure_Band'] = pd.cut(df['YearsAtCompany'], bins=[-1, 1, 5, 10, 20, 100], labels=['0-1', '2-5', '6-10', '11-20', '20+']).astype(str)
df['Distance_Band'] = pd.cut(df['DistanceFromHome'], bins=[0, 5, 15, 100], labels=['Near (1-5 km)', 'Medium (6-15 km)', 'Far (16+ km)']).astype(str)

df['Education_Level'] = df['Education'].map({1: 'Below College', 2: 'College', 3: 'Bachelor', 4: 'Master', 5: 'Doctor'})
df['Job_Satisfaction_Level'] = df['JobSatisfaction'].map({1: 'Low', 2: 'Medium', 3: 'High', 4: 'Very High'})
df['Work_Life_Balance_Level'] = df['WorkLifeBalance'].map({1: 'Bad', 2: 'Good', 3: 'Better', 4: 'Best'})

df['Satisfaction_Score'] = df[['EnvironmentSatisfaction', 'JobSatisfaction', 'RelationshipSatisfaction', 'WorkLifeBalance']].mean(axis=1).round(2)
df['Promotion_Wait_Band'] = pd.cut(df['YearsSinceLastPromotion'], bins=[-1, 1, 4, 100], labels=['0-1 yrs', '2-4 yrs', '5+ yrs']).astype(str)
show(df[['Attrition', 'Attrition_Flag', 'Tenure_Band', 'Distance_Band', 'Education_Level', 'Satisfaction_Score', 'Promotion_Wait_Band']].head())

df.to_csv(PROCESSED / 'hr_cleaned.csv', index=False)
print('Saved', df.shape, 'to', PROCESSED / 'hr_cleaned.csv')
print('Overall attrition rate: %.1f%%' % (df['Attrition_Flag'].mean() * 100))
