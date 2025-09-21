SELECT 
    u.id AS user_id,
    u.gender,
    u.current_age AS age,
    EXTRACT(YEAR FROM t.date) AS year,
    u.yearly_income AS income,
    COUNT(DISTINCT c.id) AS num_cards,
    COUNT(t.id) AS total_transactions,
    SUM(t.amount) AS total_volume,
    AVG(t.amount) AS avg_transaction
FROM users_data u
LEFT JOIN cards_data c 
    ON u.id = c.client_id
LEFT JOIN transactions_data t 
    ON c.id = t.card_id
WHERE EXTRACT(YEAR FROM t.date) IS NOT NULL
GROUP BY 1,2,3,4,5