Q1. How are customers distributed across the observed premium-rate tiers?
SELECT
    ROUND(Premium / Expenses * 100, 2) AS premium_rate,
    COUNT(*) AS customer_count,
    ROUND(AVG(Expenses), 2) AS average_expenses,
    ROUND(AVG(Premium), 2) AS average_premium
FROM insurance
WHERE Expenses > 0
GROUP BY ROUND(Premium / Expenses * 100, 2)
ORDER BY premium_rate;
