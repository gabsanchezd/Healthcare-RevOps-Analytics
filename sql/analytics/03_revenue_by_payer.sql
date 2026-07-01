-- =====================================================================
-- 03_revenue_by_payer.sql
-- Phase 5 - Analytics: revenue by payer.
-- Business question: which payers drive the most revenue - and what do
-- they actually PAY versus what we bill them?
--
-- This file has two queries that together tell the real revenue story:
--   A) BILLED vs ALLOWED from fact_claims (what we charged / what payers
--      agreed to). Consistent with 01_revenue_by_provider.sql.
--   B) COLLECTED from fact_payments (actual cash received). This is the
--      truest revenue number - billed is a list price, collected is money
--      in the bank.
-- Reading A and B side by side shows the gap between billing and cash,
-- which is the heart of revenue cycle management.
-- =====================================================================

-- QUERY A | Billed and allowed by payer (from claims).
SELECT
    d.payer_name,
    COUNT(*)                            AS claim_count,
    SUM(c.charge_amount)                AS total_billed,
    SUM(c.allowed_amount)               AS total_allowed,
    ROUND(100.0 * SUM(c.allowed_amount) / SUM(c.charge_amount), 1)
                                        AS allowed_pct_of_billed
FROM fact_claims c
JOIN dim_payer d ON c.payer_key = d.payer_key
GROUP BY d.payer_name
ORDER BY total_billed DESC;


-- QUERY B | Actual cash collected by payer (from payments).
-- total_payment already nets reversals (reversals are negative rows),
-- so SUM gives true net cash. Split into insurance vs patient portions.
SELECT
    d.payer_name,
    COUNT(*)                            AS payment_rows,
    ROUND(SUM(p.total_payment), 2)      AS total_collected,
    ROUND(SUM(p.insurance_payment), 2)  AS insurance_collected,
    ROUND(SUM(p.patient_payment), 2)    AS patient_collected
FROM fact_payments p
JOIN dim_payer d ON p.payer_key = d.payer_key
GROUP BY d.payer_name
ORDER BY total_collected DESC;