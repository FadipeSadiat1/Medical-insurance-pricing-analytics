SELECT
    CASE
        WHEN Age BETWEEN 18 AND 30 THEN '18-30'
        WHEN Age BETWEEN 31 AND 45 THEN '31-45'
        WHEN Age BETWEEN 46 AND 60 THEN '46-60'
        ELSE '61-64'
    END AS age_group,

    Discount_eligibility,

    COUNT(*) AS record_count,

    ROUND(AVG(Age), 2) AS average_age,

    ROUND(AVG(BMI), 2) AS average_bmi,

    ROUND(AVG(Expenses), 2) AS average_expenses,

    ROUND(SUM(Expenses), 2) AS total_expenses
FROM insurance
GROUP BY
    age_group,
    Discount_eligibility
ORDER BY
    age_group,
    Discount_eligibility;
