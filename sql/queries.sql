-- queries.sql

-- 1. Top 10 States by Transaction Amount
SELECT state,
SUM(transaction_amount) AS total_transaction_amount
FROM aggregated_transaction
GROUP BY state
ORDER BY total_transaction_amount DESC
LIMIT 10;


-- 2. Top 10 States by Transaction Count
SELECT state,
SUM(transaction_count) AS total_transaction_count
FROM aggregated_transaction
GROUP BY state
ORDER BY total_transaction_count DESC
LIMIT 10;


-- 3. Most Popular Payment Type
SELECT transaction_type,
SUM(transaction_count) AS total_transaction_count
FROM aggregated_transaction
GROUP BY transaction_type
ORDER BY total_transaction_count DESC;


-- 4. Top Transaction Types by Amount
SELECT transaction_type,
SUM(transaction_amount) AS total_amount
FROM aggregated_transaction
GROUP BY transaction_type
ORDER BY total_amount DESC;


-- 5. Year-wise Transaction Growth
SELECT year,
SUM(transaction_amount) AS yearly_total
FROM aggregated_transaction
GROUP BY year
ORDER BY year;


-- 6. Quarter-wise Transaction Analysis
SELECT quarter,
SUM(transaction_amount) AS quarterly_total
FROM aggregated_transaction
GROUP BY quarter
ORDER BY quarter;


-- 7. Top Brands by User Activity
SELECT brand,
SUM(transaction_count) AS total_usage
FROM aggregated_user
GROUP BY brand
ORDER BY total_usage DESC
LIMIT 10;


-- 8. State-wise Registered Users
SELECT state,
SUM(registered_users) AS total_users
FROM aggregated_user
GROUP BY state
ORDER BY total_users DESC;


-- 9. State-wise App Opens
SELECT state,
SUM(app_opens) AS total_app_opens
FROM aggregated_user
GROUP BY state
ORDER BY total_app_opens DESC;


-- 10. Insurance Type Analysis
SELECT insurance_type,
SUM(premium_amount) AS total_premium
FROM aggregated_insurance
GROUP BY insurance_type
ORDER BY total_premium DESC;


-- 11. State-wise Insurance Premium
SELECT state,
SUM(premium_amount) AS total_premium
FROM aggregated_insurance
GROUP BY state
ORDER BY total_premium DESC;


-- 12. Top 10 States by Insurance Premium
SELECT state,
SUM(premium_amount) AS total_premium
FROM aggregated_insurance
GROUP BY state
ORDER BY total_premium DESC
LIMIT 10;


-- 13. User Growth by Year
SELECT year,
SUM(registered_users) AS total_users
FROM aggregated_user
GROUP BY year
ORDER BY year;


-- 14. App Opens by Year
SELECT year,
SUM(app_opens) AS total_app_opens
FROM aggregated_user
GROUP BY year
ORDER BY year;


-- 15. Quarter-wise Insurance Analysis
SELECT quarter,
SUM(premium_amount) AS quarterly_premium
FROM aggregated_insurance
GROUP BY quarter
ORDER BY quarter;