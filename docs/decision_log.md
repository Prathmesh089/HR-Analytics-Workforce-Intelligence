# Decision Log

| Decision | Current project rule | Reason / caveat |
|---|---|---|
| Exact duplicate rows | Remove exact duplicates | Prevent identical repeated records from inflating counts |
| Missing manager tenure | Exclude rows missing `YearsWithCurrManager` | Retains a complete analysis field; removed group has 14.0% attrition vs 16.2% retained, so selection effects remain possible |
| Conflicting employee IDs | Keep first row per `EmpID` | Deterministic for reproducibility; not a substitute for source-system resolution |
| Constant columns | Drop `EmployeeCount`, `StandardHours`, `Over18` | No analytical variation in this dataset |
| Attrition target | `Yes` = 1, `No` = 0 | Binary target for analysis and model demonstration |
| Risk bands | Low / Medium / High score intervals in the model script | Descriptive grouping for evaluating score separation; not operational employee labels |
| Replacement cost | 50% of annual salary | Explicit illustrative assumption; not a verified HR cost |
| Overtime scenario | Close 50% of observed attrition-rate gap | Sensitivity scenario only; not a causal estimate or forecast |
| Currency | Preserve source numeric units | Source file does not establish currency |

## Responsible-use boundary

The project is a portfolio demonstration on a static sample dataset. Statistical associations are not causal findings. Model risk scores must not be used for decisions about hiring, firing, promotion, pay, discipline or other employment outcomes.
