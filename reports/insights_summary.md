# Insights Summary

This report summarises outputs from the executed Python and SQL pipeline. The analysis uses 1,413 cleaned records from a supplied 1,480-row HR sample dataset. It is descriptive and exploratory; it does not establish why employees leave.

## Headline results

- **1,413** unique employee records after cleaning.
- **229** records labelled as leavers.
- **16.2%** attrition in the cleaned sample.
- Average age: **36.9**; average monthly income: **6,520** dataset currency units; average tenure: **7.0 years**.

## Segment observations

| Segment | Observed result |
|---|---|
| Overtime | 30.9% attrition among employees recorded with overtime, compared with 10.3% without overtime (approximately 3.0×) |
| Sales Representative | 40.2% (33 of 82 records) |
| Gender | No statistically significant association in the categorical chi-square test (p = 0.2868) |
| Job role | Job role is associated with attrition in the categorical test; Cramér's V = 0.2467 |
| Overtime | Cramér's V = 0.2500 in the categorical test |

See `reports/tables/` for segment denominators, detailed p-values and effect sizes. Statistical significance does not prove causality; multiple comparisons and the sample's limitations should be considered.

## Model evaluation

The held-out test results from the current pipeline are:

| Model | Accuracy | Precision | Recall | F1 | ROC AUC |
|---|---:|---:|---:|---:|---:|
| Majority baseline | 0.837 | 0.000 | 0.000 | 0.000 | 0.500 |
| Logistic regression | 0.753 | 0.357 | 0.652 | 0.462 | 0.814 |
| Random Forest | 0.869 | 0.622 | 0.500 | 0.554 | 0.818 |

Out-of-fold risk-score ROC AUC: **0.805**. Out-of-fold risk bands showed actual attrition rates of **6.6% Low**, **33.1% Medium**, and **72.9% High**. The held-out Random Forest recall of 0.500 means the model misses a substantial share of leavers at the default threshold. These scores are educational demonstrations, not an employee watch-list for real-world action.

## Assumption-based business impact

- Estimated replacement cost of observed leavers: **6,527,736 dataset currency units**, using a replacement-cost assumption of 50% of annual salary.
- The overtime scenario estimates a potential saving of **1,174,937 dataset currency units** if 50% of the observed overtime/non-overtime attrition-rate gap were closed and the cost assumption held.

These are scenario calculations, not actual accounting costs, forecasts, or guaranteed savings. The dataset does not identify a currency. Validate assumptions with HR and Finance before business use.

## Recommendations for a hypothetical HR team

1. Review overtime patterns alongside role, workload, scheduling and compensation before drawing conclusions.
2. Examine roles with high observed attrition using both rates and headcounts; a high rate in a small group is not the same as the largest number of leavers.
3. Review early-tenure onboarding and support using the detailed tenure tables.
4. Investigate compensation, satisfaction and career progression as hypotheses for further research, not established causes.
5. If testing retention interventions, define measurable outcomes and compare results over time with appropriate privacy and fairness safeguards.

## Limitations and responsible use

- The dataset is a static sample and may not represent a real employer or current workforce.
- Cleaning removes records with missing manager-tenure values and conflicting duplicate IDs. The removed records have a 14.0% attrition rate versus 16.2% in the retained records; this may affect comparisons.
- Observational associations do not demonstrate causal drivers.
- Model metrics come from this dataset and may not generalise to new populations or future periods.
- Never use these exploratory risk scores to hire, fire, promote, compensate, discipline or otherwise make decisions about individuals.
- Financial outputs depend on assumptions and unspecified currency units.
