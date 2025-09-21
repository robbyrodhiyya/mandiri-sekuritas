WITH yearly_trx AS (
	SELECT 
	    u.id AS user_id,
	    EXTRACT(YEAR FROM t.date) AS year,
	    MAX(u.yearly_income) AS income,
	    SUM(t.amount) AS total_spending
	FROM users_data u
	LEFT JOIN cards_data c 
	    ON u.id = c.client_id
	LEFT JOIN transactions_data t 
	    ON c.id = t.card_id
	GROUP BY 1,2
)
SELECT
	user_id,
	total_debt,
	credit_score,
	income,
	(COUNT(DISTINCT year) * income) AS lifetime_income,
	SUM(total_spending) AS total_spending,
    ROUND(SUM(total_spending)::numeric / NULLIF((COUNT(DISTINCT year) * income),0)::numeric, 2) AS spending_to_income_ratio
FROM yearly_trx y 
LEFT JOIN users_data u
	ON u.id = y.user_id
GROUP BY 1,2,3,4