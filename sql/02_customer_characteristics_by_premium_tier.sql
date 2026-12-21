SELECT
    ROUND(Premium / Expenses * 100, 2) AS premium_rate,
    Region,
    COUNT(*) AS customer_count,
    ROUND(AVG(Age), 2) AS average_age,
    ROUND(AVG(BMI), 2) AS average_bmi,
    ROUND(AVG(Children), 2) AS average_children,
    ROUND(AVG(Expenses), 2) AS average_expenses
FROM insurance
WHERE Expenses > 0
GROUP BY
    ROUND(Premium / Expenses * 100, 2),
    Region
ORDER BY
    premium_rate,
    customer_count DESC;
