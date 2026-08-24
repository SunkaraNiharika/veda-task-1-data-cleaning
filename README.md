# Veda Technology Internship — Task 1
## Data Cleaning and Preprocessing

### Objective
Clean and prepare a raw Titanic passenger dataset for reliable analysis by identifying and resolving missing values, duplicate rows, inconsistent text formatting, and data-type issues.

### Tools
- Python
- Pandas
- Excel/CSV
- Jupyter Notebook

### Dataset
Titanic passenger dataset containing passenger class, survival status, name, sex, age, family counts, ticket, fare, cabin and embarkation information.

### Data Quality Checks
The raw dataset was inspected using:
- `df.info()`
- `df.isnull().sum()`
- `df.duplicated().sum()`

### Cleaning Actions
| Issue | Action |
|---|---|
| Missing Age | Filled with the median age (28.00) |
| Missing Embarked | Filled with the most frequent value (S) |
| Missing Cabin | Replaced missing values with `Unknown` to preserve the column |
| Duplicate rows | Checked and removed exact duplicates |
| Text formatting | Trimmed whitespace and standardized `Sex` and `Embarked` |
| Numeric data types | Explicitly converted numeric columns using `pd.to_numeric()` |

### Validation
- Rows before: 891
- Rows after: 891
- Missing cells before: 866
- Missing cells after: 0
- Duplicate rows before: 0
- Duplicate rows after: 0

### Project Files
- `data/raw_titanic.csv` — original dataset
- `data/cleaned_titanic.csv` — cleaned dataset
- `change_log.csv` — record of issues and fixes
- `clean_data.py` — reproducible cleaning script
- `notebooks/data_cleaning.ipynb` — notebook version
- `validation_summary.json` — validation results
- `reports/` — project report

### Conclusion
The dataset was inspected before cleaning, cleaned using reproducible Pandas steps, and validated again after preprocessing. The cleaned CSV is ready for reliable downstream analysis.
