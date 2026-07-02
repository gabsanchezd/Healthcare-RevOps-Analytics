-- =====================================================================
-- 05_idr_win_rate.sql
-- Phase 5 - Analytics: IDR (Independent Dispute Resolution) performance.
-- Background: the federal No Surprises Act sends out-of-network payment
-- disputes to arbitration. Each side submits an offer; an arbiter picks
-- one. We track how often we WIN and how much EXTRA money IDR recovers.
--
-- Business questions:
--   - What is our IDR win rate?
--   - How much additional reimbursement did IDR generate?
--   - Which payers do we win against, and which take longest to decide?
-- win_flag is 1 when idr_status = 'Won' (derived in the fact loader).
-- =====================================================================

-- QUERY A | Overall IDR performance (the headline).
-- Win rate is computed on DECIDED cases only (Won + Lost). Cases still in
-- Negotiation/Pending are excluded, since counting unfinished disputes as
-- "not won" would understate true performance.
SELECT
    COUNT(*)                                           AS total_cases,
    SUM(CASE WHEN idr_status IN ('Idr Won','Idr Lost')
             THEN 1 ELSE 0 END)                        AS decided_cases,
    SUM(win_flag)                                      AS cases_won,
    ROUND(100.0 * SUM(win_flag)
          / NULLIF(SUM(CASE WHEN idr_status IN ('Idr Won','Idr Lost')
                            THEN 1 ELSE 0 END), 0), 1) AS win_rate_decided_pct,
    ROUND(SUM(additional_collected), 2)                AS additional_reimbursement,
    ROUND(AVG(determination_days), 1)                  AS avg_determination_days
FROM fact_idr;


-- QUERY B | IDR performance by payer.
-- Ordered by additional reimbursement - shows where IDR pays off most.
SELECT
    d.payer_name,
    COUNT(*)                                        AS idr_cases,
    SUM(f.win_flag)                                 AS cases_won,
    ROUND(100.0 * SUM(f.win_flag) / COUNT(*), 1)    AS win_rate_pct,
    ROUND(SUM(f.additional_collected), 2)           AS additional_reimbursement,
    ROUND(AVG(f.determination_days), 1)             AS avg_determination_days
FROM fact_idr f
JOIN dim_payer d ON f.payer_key = d.payer_key
GROUP BY d.payer_name
ORDER BY additional_reimbursement DESC;


-- QUERY C | IDR performance by dispute type.
-- Some dispute types are more winnable than others - this guides where
-- to focus arbitration effort.
SELECT
    idr_type,
    COUNT(*)                                        AS idr_cases,
    ROUND(100.0 * SUM(win_flag) / COUNT(*), 1)      AS win_rate_pct,
    ROUND(SUM(additional_collected), 2)             AS additional_reimbursement
FROM fact_idr
WHERE idr_type IS NOT NULL AND TRIM(idr_type) <> ''
GROUP BY idr_type
ORDER BY idr_cases DESC;