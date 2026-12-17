# Data Cleaning Notes

## Row reconciliation

| Step | Rows affected / remaining |
|---|---:|
| Raw source records | 1,480 |
| Exact duplicate rows removed | 7 |
| Records missing `YearsWithCurrManager` removed | 57 |
| Additional duplicate `EmpID` records removed (first retained) | 3 |
| **Clean employee records** | **1,413** |

## Other transformations

- Standardised `TravelRarely` to `Travel_Rarely` (8 records).
- Dropped constant columns: `EmployeeCount`, `StandardHours`, and `Over18`.
- Added `Attrition_Flag` and derived tenure, distance, education, satisfaction and promotion-wait groupings.

## Duplicate employee IDs

Three employee IDs had conflicting duplicate records. The pipeline keeps the first occurrence for each duplicated `EmpID`. This is a deterministic rule for this portfolio exercise, but it does not establish which conflicting record is factually correct. A real data workflow should resolve these records against an authoritative HR source or document a domain-approved rule.

## Missing manager-tenure values

The pipeline removes 57 records with missing `YearsWithCurrManager`. Their attrition rate is 14.0%, compared with 16.2% among retained records. The difference is not proof that deletion is unbiased. The cleaned analysis therefore describes the retained sample, and the missingness should be considered when interpreting results.

## Difference from the original Power BI dashboard

The original dashboard shows 1,416 records because it did not remove the three conflicting duplicate employee IDs. The cleaned pipeline uses 1,413 unique employee IDs. The three duplicate records are stayers in this dataset, so the 229 leaver count and 16.2% attrition rate remain unchanged.
