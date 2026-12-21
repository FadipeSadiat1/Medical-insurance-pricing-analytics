# Medical Insurance Pricing & Expense Intelligence

**An SQL and Python portfolio project investigating premium calculation rules, medical expense patterns, and customer cost concentration.**

## Executive summary

This project analyzes 1,338 medical insurance records to answer six business questions. Using SQLite for querying and Python for validation and visualization, the analysis uncovered a consistent age-band premium formula and identified expense differences across BMI, eligibility, and regional segments.

**Standout discovery:** All 1,338 records follow an observed premium calculation rule within a tolerance of 0.001: ages 18–30 use 1% of expenses, ages 31–60 use 2%, and ages 61–64 use 4%. This is a pattern in the dataset, not a verified real-world insurance pricing policy.

## Business objectives

1. How are records distributed across observed premium-rate tiers?
2. Which customer characteristics are associated with those tiers, and is there an underlying rule?
3. Which age and BMI combinations have the highest average medical expenses?
4. How does discount eligibility relate to expenses within age groups?
5. Which regions have the highest concentration of high-expense records?
6. Which age and eligibility segments contribute most to total expenses?

## Tools and methods

- **Python:** Pandas for data inspection and SQLite integration; Matplotlib for charts.
- **SQLite:** `CASE`, `GROUP BY`, `COUNT`, `AVG`, `SUM`, CTEs, and window functions.
- **Data quality:** Missing-value, duplicate, category, data-type, and calculation checks.
- **Visualization:** Four charts communicating segment comparisons and expense concentration.

## Data overview and quality

| Measure | Finding |
| --- | --- |
| Records | 1,338 |
| Columns | 8 |
| Missing values | 0 |
| Exact duplicate pairs | 1 |
| Duplicate handling | Retained; no unique customer ID to establish that records represent the same person |

Fields: `Age`, `Gender`, `BMI`, `Children`, `Discount_eligibility`, `Region`, `Expenses`, `Premium`.

### Dataset Source and License
The dataset used in this project was obtained from Kaggle.
- **Source:** [Health Insurance Dataset on Kaggle](https://www.kaggle.com/datasets/imtkaggleteam/health-insurance-dataset)
- **Records analyzed:** 1,338
- **Features:** 8
- **License:** MIT License (as displayed on the Kaggle dataset page)
The dataset was used for educational and portfolio purposes to investigate medical insurance expenses, premium calculation patterns, and customer segmentation using Python and SQL.

## Findings by business question

### 1. Premium-rate distribution

| Observed rate | Records | Average expenses |
| --- | ---: | ---: |
| 1% | 444 | 9,397.55 |
| 2% | 803 | 14,528.72 |
| 4% | 91 | 21,063.16 |

The 2% tier contains approximately 60% of records. Premiums are calculated from expenses in this dataset, so these tiers should not be treated as independent predictors of expense.

![Premium-rate distribution](visualizations/01_premium_rate_distribution.png)

### 2. Reverse-engineering the observed premium formula

| Age | Rate | Records |
| --- | ---: | ---: |
| 18–30 | 1% | 444 |
| 31–60 | 2% | 803 |
| 61–64 | 4% | 91 |

A SQL validation check found **zero exceptions among 1,338 records** at a numerical tolerance of 0.001. The observed rule is `Premium = Expenses × age-band rate`. It does not establish the actual pricing practices of any insurer.

### 3. Age and BMI expense segmentation

- Highest average expenses: ages **61–64**, BMI **30+**, at **21,484.36** across 63 records.
- Lowest average expenses: ages **18–30**, BMI **below 25**, at **6,609.33** across 103 records.
- Higher BMI often coincided with higher expenses, but the pattern was not uniform across all age bands.

![Age and BMI expenses](visualizations/02_age_bmi_expenses.png)

### 4. Discount eligibility and expenses

Within every age band, records marked `yes` for discount eligibility had higher average expenses than those marked `no`. Across all ages, eligible records comprised **274 of 1,338 records (20.5%)** but accounted for approximately **49.46%** of total expenses.

The business meaning of `Discount_eligibility` requires confirmation; the analysis does not show that eligibility causes expenses to increase.

![Discount eligibility and expenses](visualizations/03_discount_eligibility_expenses.png)

### 5. Regional high-expense concentration

Using **Expenses > 20,000** as an exploratory threshold:

| Region | Average expenses | High-expense share |
| --- | ---: | ---: |
| Southeast | 14,735.41 | 24.18% |
| Northeast | 13,406.38 | 20.99% |
| Northwest | 12,417.58 | 18.77% |
| Southwest | 12,346.94 | 17.23% |

Southeast has the highest average expense and largest high-expense proportion. The threshold is an analytical choice, not an industry benchmark.

### 6. Contribution to total expenses

The **46–60, not discount-eligible** segment contributes the largest share of total expenses (**23.27%**, 339 records). By contrast, **61–64, discount-eligible** has the highest average expense (**38,929.61**) but contributes only **4.82%** because it contains 22 records.

![Customer expense contribution](visualizations/04_customer_expense_contribution.png)

## Business recommendations

1. **Separate expense volume from expense intensity.** Use total expenses to prioritize broad monitoring and average expenses to identify high-cost segments.
2. **Investigate the eligibility variable.** Its association with expenses is substantial, but its meaning and assignment process are unknown.
3. **Review regional composition.** Test whether age, BMI, and eligibility differences explain Southeast's higher expense concentration.
4. **Validate data-generation rules before modeling.** Because `Premium` is derived from `Expenses` and age, treating it as an independent predictor would risk circular analysis.

## Project structure

```text
Medical insurance Github/
├── data/
│   └── medical_insurance.csv.xlsx
├── database/
│   └── insurance.db
├── scripts/
│   └── convert_to_sqlite.py
├── sql/
│   ├── 01_premium_rate_distribution.sql
│   ├── 02_customer_characteristics_by_premium_tier.sql
│   ├── 03_age_bmi_expense_analysis.sql
│   ├── 04_discount_eligibility_analysis.sql
│   ├── 05_regional_expense_analysis.sql
│   └── 06_customer_expense_segments.sql
├── visualizations/
│   ├── 01_premium_rate_distribution.png
│   ├── 02_age_bmi_expenses.png
│   ├── 03_discount_eligibility_expenses.png
│   └── 04_customer_expense_contribution.png
└── README.md
```

## How to reproduce

1. Install Python with `pandas`, `openpyxl`, and `matplotlib`.
2. Place the original workbook in `data/`.
3. Run `scripts/convert_to_sqlite.py` to create `database/insurance.db`.
4. Execute the queries in `sql/` against the `insurance` table.
5. Run the visualization code to regenerate the charts.

**Portability note:** The initial conversion script used an absolute Windows path. Update it to use the project directory before publishing a fully reproducible repository.

## Limitations

- This is an observational dataset; associations do not establish causation.
- No customer identifier is available to resolve the exact duplicate pair.
- Monetary units, time periods, and the operational meaning of discount eligibility are not confirmed.
- The age-based premium rule may be synthetic or dataset-specific.
- Regional and segment comparisons are descriptive and have not been adjusted for all possible confounders.

## Skills demonstrated

**SQL querying · Data-quality assessment · Business segmentation · Rule validation · Python/Pandas · SQLite · Data visualization · Insight communication**
