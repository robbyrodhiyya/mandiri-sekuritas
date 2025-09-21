WITH card_summary AS (
    SELECT 
        client_id,
        COUNT(DISTINCT id) AS num_cards,
        SUM(credit_limit) AS total_credit_limit,
        MAX(acct_open_date) AS latest_card_open_date
    FROM cards_data
    GROUP BY client_id
),
trx_summary AS (
    SELECT
        client_id,
        COUNT(*) AS total_trx,
        SUM(amount) AS total_trx_amount,
        MIN(DATE(date)) AS first_trx_date,
        MAX(DATE(date)) AS last_trx_date
    FROM transactions_data
    GROUP BY client_id
)
SELECT 
    u.id AS user_id,
    u.gender,
    u.current_age,
    u.retirement_age,
    u.birth_year,
    u.birth_month,
    u.address,
    u.latitude,
    u.longitude,
    u.per_capita_income,
    u.yearly_income,
    u.total_debt,
    u.credit_score,
    COALESCE(c.num_cards, 0) AS num_cards,
    COALESCE(c.total_credit_limit, 0) AS total_credit_limit,
    COALESCE(c.latest_card_open_date, NULL) AS latest_card_open_date,
    COALESCE(t.total_trx, 0) AS total_trx,
    COALESCE(t.total_trx_amount, 0) AS total_trx_amount,
    COALESCE(t.first_trx_date, NULL) AS first_trx_date,
    COALESCE(t.last_trx_date, NULL) AS last_trx_date
FROM users_data u
LEFT JOIN card_summary c ON u.id = c.client_id
LEFT JOIN trx_summary t ON u.id = t.client_id