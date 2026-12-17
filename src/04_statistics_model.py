import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent))
import sqlite3
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (accuracy_score, confusion_matrix, f1_score, precision_score, recall_score,
                             roc_auc_score, roc_curve)
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from utils import DB_PATH, TABLE_DIR, save_fig, show

conn = sqlite3.connect(DB_PATH)
df = pd.read_sql_query('SELECT * FROM employees', conn)
conn.close()
print(df.shape)

numeric = ['Age', 'MonthlyIncome', 'DistanceFromHome', 'YearsAtCompany', 'TotalWorkingYears', 'YearsInCurrentRole',
           'YearsSinceLastPromotion', 'YearsWithCurrManager', 'NumCompaniesWorked', 'PercentSalaryHike',
           'TrainingTimesLastYear', 'Satisfaction_Score', 'JobLevel', 'StockOptionLevel', 'Attrition_Flag']
plt.figure(figsize=(11, 8))
sns.heatmap(df[numeric].corr(), annot=True, fmt='.2f', cmap='coolwarm', center=0, annot_kws={'size': 7})
plt.title('Correlation Matrix')
save_fig('19_correlation_matrix')
plt.close()

categorical = ['Department', 'JobRole', 'Gender', 'MaritalStatus', 'BusinessTravel', 'OverTime', 'EducationField',
               'Tenure_Band', 'AgeGroup', 'SalarySlab', 'StockOptionLevel', 'Work_Life_Balance_Level']
rows = []
for column in categorical:
    table = pd.crosstab(df[column], df['Attrition'])
    chi2, p_value, _, _ = stats.chi2_contingency(table)
    cramers_v = np.sqrt(chi2 / (table.values.sum() * (min(table.shape) - 1)))
    rows.append([column, chi2, p_value, cramers_v])
cat_tests = pd.DataFrame(rows, columns=['feature', 'chi2', 'p_value', 'cramers_v']).sort_values('cramers_v', ascending=False)
cat_tests['significant_at_5pct'] = cat_tests['p_value'] < 0.05
cat_tests.to_csv(TABLE_DIR / 'statistical_tests_categorical.csv', index=False)
show(cat_tests.round(4))

plt.barh(cat_tests['feature'][::-1], cat_tests['cramers_v'][::-1], color='teal')
plt.xlabel("Cramer's V (strength of relationship with attrition)")
plt.title('Which Categorical Factors Are Most Related to Attrition?')
save_fig('20_cramers_v')
plt.close()

numeric_factors = ['Age', 'MonthlyIncome', 'DistanceFromHome', 'YearsAtCompany', 'TotalWorkingYears', 'YearsInCurrentRole',
                   'YearsSinceLastPromotion', 'YearsWithCurrManager', 'NumCompaniesWorked', 'PercentSalaryHike',
                   'TrainingTimesLastYear', 'Satisfaction_Score']
stayers = df[df['Attrition'] == 'No']
leavers = df[df['Attrition'] == 'Yes']
rows = []
for column in numeric_factors:
    u_stat, p_value = stats.mannwhitneyu(stayers[column], leavers[column])
    effect = 2 * u_stat / (len(stayers) * len(leavers)) - 1
    rows.append([column, stayers[column].median(), leavers[column].median(), p_value, effect])
num_tests = pd.DataFrame(rows, columns=['feature', 'median_stayers', 'median_leavers', 'p_value', 'effect_size'])
num_tests['significant_at_5pct'] = num_tests['p_value'] < 0.05
num_tests = num_tests.reindex(num_tests['effect_size'].abs().sort_values(ascending=False).index)
num_tests.to_csv(TABLE_DIR / 'statistical_tests_numeric.csv', index=False)
show(num_tests.round(4))

features = ['Age', 'BusinessTravel', 'Department', 'DistanceFromHome', 'Education', 'EducationField', 'EnvironmentSatisfaction',
            'Gender', 'JobInvolvement', 'JobLevel', 'JobRole', 'JobSatisfaction', 'MaritalStatus', 'MonthlyIncome', 'NumCompaniesWorked',
            'OverTime', 'PercentSalaryHike', 'PerformanceRating', 'RelationshipSatisfaction', 'StockOptionLevel', 'TotalWorkingYears',
            'TrainingTimesLastYear', 'WorkLifeBalance', 'YearsAtCompany', 'YearsInCurrentRole', 'YearsSinceLastPromotion', 'YearsWithCurrManager']
X = pd.get_dummies(df[features], drop_first=True)
y = df['Attrition_Flag']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
baseline = 1 - y_test.mean()
print('Training rows:', len(X_train), '| test rows:', len(X_test), '| input columns:', X.shape[1])
print('Baseline accuracy (always predict stays): %.3f' % baseline)

models = {
    'Logistic regression': make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000, class_weight='balanced')),
    'Random forest': RandomForestClassifier(n_estimators=300, max_depth=8, min_samples_leaf=5, class_weight='balanced_subsample', random_state=42),
}
rows = [['Majority baseline', baseline, 0.0, 0.0, 0.0, 0.5]]
for name, model in models.items():
    model.fit(X_train, y_train)
    predicted = model.predict(X_test)
    probability = model.predict_proba(X_test)[:, 1]
    rows.append([name, accuracy_score(y_test, predicted), precision_score(y_test, predicted), recall_score(y_test, predicted),
                 f1_score(y_test, predicted), roc_auc_score(y_test, probability)])
metrics = pd.DataFrame(rows, columns=['model', 'accuracy', 'precision', 'recall', 'f1', 'roc_auc'])
metrics.to_csv(TABLE_DIR / 'model_metrics.csv', index=False)
show(metrics.round(3))

best_name = metrics.iloc[1:].sort_values('roc_auc', ascending=False).iloc[0]['model']
best_model = models[best_name]
print('Best model:', best_name)

fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
matrix = confusion_matrix(y_test, best_model.predict(X_test))
sns.heatmap(matrix, annot=True, fmt='d', cmap='Blues', ax=ax[0], xticklabels=['Stays', 'Leaves'], yticklabels=['Stays', 'Leaves'])
ax[0].set_title('Confusion Matrix - ' + best_name)
ax[0].set_xlabel('Predicted')
ax[0].set_ylabel('Actual')
for name, model in models.items():
    fpr, tpr, _ = roc_curve(y_test, model.predict_proba(X_test)[:, 1])
    ax[1].plot(fpr, tpr, label=name)
ax[1].plot([0, 1], [0, 1], 'k--', label='Random guessing')
ax[1].set_xlabel('False positive rate')
ax[1].set_ylabel('True positive rate')
ax[1].set_title('ROC Curves')
ax[1].legend()
save_fig('21_model_evaluation')
plt.close()

forest = models['Random forest']
importance = pd.Series(forest.feature_importances_, index=X.columns).sort_values(ascending=False)
importance.head(15).rename('importance').to_csv(TABLE_DIR / 'feature_importance.csv')

logit = models['Logistic regression'][-1]
coefficients = pd.Series(logit.coef_[0], index=X.columns).sort_values()

fig, ax = plt.subplots(1, 2, figsize=(14, 5))
importance.head(10).sort_values().plot(kind='barh', ax=ax[0], color='teal')
ax[0].set_title('Top 10 Features - Random Forest')
pd.concat([coefficients.head(6), coefficients.tail(6)]).plot(kind='barh', ax=ax[1], color='slateblue')
ax[1].set_title('Strongest Logistic Coefficients (standardised)')
save_fig('22_feature_importance')
plt.close()

cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
score = cross_val_predict(models[best_name], X, y, cv=cv, method='predict_proba')[:, 1]

risk = df[['EmpID', 'Department', 'JobRole', 'MonthlyIncome', 'Attrition']].copy()
risk['risk_score'] = score.round(3)
risk['risk_band'] = pd.cut(risk['risk_score'], bins=[-0.001, 0.35, 0.65, 1.0], labels=['Low', 'Medium', 'High']).astype(str)
risk.to_csv(TABLE_DIR / 'attrition_risk_scores.csv', index=False)

validation = risk.groupby('risk_band').agg(employees=('EmpID', 'count'), leavers=('Attrition', lambda s: (s == 'Yes').sum())).reindex(['Low', 'Medium', 'High'])
validation['actual_attrition_rate_pct'] = (100 * validation['leavers'] / validation['employees']).round(1)
validation.to_csv(TABLE_DIR / 'risk_band_validation.csv')
show(validation)
print('Cross-validated ROC AUC: %.3f' % roc_auc_score(y, score))

show(risk[risk['Attrition'] == 'No'].sort_values('risk_score', ascending=False).head(10))
