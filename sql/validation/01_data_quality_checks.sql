-- =====================================================================
-- 01_data_quality_checks.sql
-- Phase 4.3 - Warehouse validation / data-quality checks.
-- Purpose: PROVE the loaded warehouse is trustworthy before any analysis.
-- Read the comment above each query for what a healthy answer looks like.
-- =====================================================================

-- CHECK 1 | Row counts per fact table.
-- Healthy: counts match the source CSV row counts (fact_claims = 23,103).
SELECT 'fact_claims'             AS table_name, COUNT(*) AS row_count FROM fact_claims
UNION ALL SELECT 'fact_payments',            COUNT(*) FROM fact_payments
UNION ALL SELECT 'fact_appointments',        COUNT(*) FROM fact_appointments
UNION ALL SELECT 'fact_calls',               COUNT(*) FROM fact_calls
UNION ALL SELECT 'fact_marketing',           COUNT(*) FROM fact_marketing
UNION ALL SELECT 'fact_idr',                 COUNT(*) FROM fact_idr
UNION ALL SELECT 'fact_collector_activity',  COUNT(*) FROM fact_collector_activity
UNION ALL SELECT 'fact_claim_aging',         COUNT(*) FROM fact_claim_aging;


-- CHECK 2 | Orphan rate on fact_claims (keys that fell back to -1 Unknown).
-- Healthy: small percentages. A large % means business keys in claims
-- did not match the dimension (a cleaning/standardization gap).
SELECT
    COUNT(*)                                            AS total_claims,
    SUM(CASE WHEN patient_key  = -1 THEN 1 ELSE 0 END)  AS unknown_patient,
    SUM(CASE WHEN provider_key = -1 THEN 1 ELSE 0 END)  AS unknown_provider,
    SUM(CASE WHEN payer_key    = -1 THEN 1 ELSE 0 END)  AS unknown_payer,
    SUM(CASE WHEN cpt_key      = -1 THEN 1 ELSE 0 END)  AS unknown_cpt,
    ROUND(100.0 * SUM(CASE WHEN payer_key = -1 THEN 1 ELSE 0 END)
          / COUNT(*), 2)                                AS pct_unknown_payer
FROM fact_claims;


-- CHECK 3 | Date resolution on fact_claims.
-- Healthy: unknown dates should be only those genuinely missing in the
-- source (NaN), NOT dates lost to a too-narrow calendar. If high, widen
-- dim_calendar in config/warehouse.yml and reload.
SELECT
    COUNT(*)                                                   AS total_claims,
    SUM(CASE WHEN service_date_key    = -1 THEN 1 ELSE 0 END)  AS unknown_service_date,
    SUM(CASE WHEN submission_date_key = -1 THEN 1 ELSE 0 END)  AS unknown_submission_date
FROM fact_claims;


-- CHECK 4 | Referential integrity: every claim key must exist in its dim.
-- Healthy: ZERO broken_links for every dimension.
SELECT 'patient' AS dim, COUNT(*) AS broken_links
FROM fact_claims f LEFT JOIN dim_patient d ON f.patient_key = d.patient_key
WHERE d.patient_key IS NULL
UNION ALL
SELECT 'provider', COUNT(*)
FROM fact_claims f LEFT JOIN dim_provider d ON f.provider_key = d.provider_key
WHERE d.provider_key IS NULL
UNION ALL
SELECT 'payer', COUNT(*)
FROM fact_claims f LEFT JOIN dim_payer d ON f.payer_key = d.payer_key
WHERE d.payer_key IS NULL
UNION ALL
SELECT 'cpt', COUNT(*)
FROM fact_claims f LEFT JOIN dim_cpt d ON f.cpt_key = d.cpt_key
WHERE d.cpt_key IS NULL;


-- CHECK 5 | Financial sanity: allowed_amount should not exceed charge_amount.
-- Healthy: 0. Any rows here are data worth inspecting.
SELECT COUNT(*) AS allowed_gt_charge
FROM fact_claims
WHERE allowed_amount IS NOT NULL
  AND charge_amount  IS NOT NULL
  AND allowed_amount > charge_amount;


-- CHECK 6 | Duplicate claim_id in fact_claims.
-- Healthy: ZERO rows (claim_id is unique: 23,103 rows = 23,103 unique ids).
SELECT claim_id, COUNT(*) AS times_loaded
FROM fact_claims
GROUP BY claim_id
HAVING COUNT(*) > 1;


-- CHECK 7 | Derived-flag sanity: denial_flag must agree with claim_status.
-- Healthy: ZERO rows.
SELECT claim_status, denial_flag, COUNT(*) AS n
FROM fact_claims
WHERE (LOWER(claim_status) = 'denied' AND denial_flag <> 1)
   OR (LOWER(claim_status) <> 'denied' AND denial_flag = 1)
GROUP BY claim_status, denial_flag;