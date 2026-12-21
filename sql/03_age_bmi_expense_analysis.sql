SELECT
    CASE
        WHEN Age BETWEEN 18 AND 30 THEN '18-30'
        WHEN Age BETWEEN 31 AND 45 THEN '31-45'
        WHEN Age BETWEEN 46 AND 60 THEN '46-60'
        ELSE '61-64'
    END AS age_group,

    CASE
        WHEN BMI < 25 THEN 'Below 25'
        WHEN BMI < 30 THEN '25-29.9'
        ELSE '30 and above'
    END AS bmi_group,
    COUNT(*) AS record_count,
    ROUND(AVG(Expenses), 2) AS average_expenses,
    ROUND(MIN(Expenses), 2) AS minimum_expenses,
    ROUND(MAX(Expenses), 2) AS maximum_expenses
FROM insurance
GROUP BY age_group, bmi_group
ORDER BY average_expenses DESC;
