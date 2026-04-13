SELECT user_id, SUM(amount) AS total_amount
FROM transactions
GROUP BY user_id
ORDER BY total_amount DESC
LIMIT 10;