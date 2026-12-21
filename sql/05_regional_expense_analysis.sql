SELECT
    Region,

    COUNT(*) AS total_records,

    ROUND(AVG(Expenses), 2) AS average_expenses,

    ROUND(SUM(Expenses), 2) AS total_expenses,

    SUM(
        CASE
            WHEN Expenses > 20000 THEN 1
            ELSE 0
        END
    ) AS high_expense_records,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN Expenses > 20000 THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS high_expense_percentage
FROM insurance
GROUP BY Region
ORDER BY high_expense_percentage DESC;
