WITH customer_segments AS (
    SELECT
        CASE
            WHEN Age BETWEEN 18 AND 30 THEN '18-30'
            WHEN Age BETWEEN 31 AND 45 THEN '31-45'
            WHEN Age BETWEEN 46 AND 60 THEN '46-60'
            ELSE '61-64'
        END AS age_group,

        Discount_eligibility,
        Expenses
    FROM insurance
),

segment_summary AS (
    SELECT
        age_group,
        Discount_eligibility,
        COUNT(*) AS record_count,
        ROUND(AVG(Expenses), 2) AS average_expenses,
        ROUND(SUM(Expenses), 2) AS total_expenses
    FROM customer_segments
    GROUP BY age_group, Discount_eligibility
)

SELECT
    age_group,
    Discount_eligibility,
    record_count,
    average_expenses,
    total_expenses,

    ROUND(
        100.0 * total_expenses /
        SUM(total_expenses) OVER (),
        2
    ) AS expense_contribution_percentage

FROM segment_summary

ORDER BY total_expenses DESC;
