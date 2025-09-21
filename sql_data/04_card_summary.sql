SELECT 
    c.id AS card_id,
    c.client_id AS user_id,
    c.card_brand,
    c.card_type,
    c.has_chip,
    c.num_cards_issued,
    c.credit_limit,
    c.acct_open_date,
    EXTRACT(YEAR FROM CURRENT_DATE) - EXTRACT(YEAR FROM c.acct_open_date) AS card_age_years,
    c.year_pin_last_changed,
    c.card_on_dark_web
FROM cards_data c