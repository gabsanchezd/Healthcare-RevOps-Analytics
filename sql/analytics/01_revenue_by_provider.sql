-- =====================================================================
-- 01_revenue_by_provider.sql
-- Phase 5 - Analytics: revenue by provider.
-- Business question: which providers generate the most billings?
--
-- Note on measures:
--   charge_amount  = what we BILLED the payer (list price)
--   allowed_amount = what the payer AGREED to pay (contracted)
--   Actual cash collected lives in fact_payments (covered in a later query).
-- The 'UNKNOWN' provider row is the -1 member: claims whose provider_id
-- did not match dim_provider. Keeping it visible is intentional - it
-- surfaces a data-quality gap instead of hiding revenue.
-- =====================================================================

SELECT
    p.provider_id,
    p.provider_name,                                 -- NULL until enriched
    COUNT(*)                            AS claim_count,
    SUM(c.charge_amount)                AS total_billed,
    SUM(c.allowed_amount)               AS total_allowed,
    ROUND(AVG(c.charge_amount), 2)      AS avg_charge_per_claim,
    ROUND(100.0 * SUM(c.allowed_amount) / SUM(c.charge_amount), 1)
                                        AS allowed_pct_of_billed
FROM fact_claims c
JOIN dim_provider p ON c.provider_key = p.provider_key
GROUP BY p.provider_id, p.provider_name
ORDER BY total_billed DESC;