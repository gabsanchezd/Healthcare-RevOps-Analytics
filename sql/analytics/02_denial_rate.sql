-- =====================================================================
-- 02_denial_rate.sql
-- Phase 5 - Analytics: denial rate.
-- Business question: what share of claims get denied, and which payers
-- deny the most?
--
-- Denial rate = denied claims / total claims. It's a core RevOps metric:
-- every denial is lost revenue or costly rework (appeals). Industry
-- benchmark is roughly 5-10%.
--
-- SQL technique: denial_flag is 1 for denied, 0 otherwise, so
-- SUM(denial_flag)/COUNT(*) is the denial rate. We multiply by 100.0
-- (not 100) to force decimal division instead of integer division.
-- =====================================================================

-- QUERY A | Overall denial rate across all claims.
SELECT
    COUNT(*)                                          AS total_claims,
    SUM(denial_flag)                                  AS denied_claims,
    ROUND(100.0 * SUM(denial_flag) / COUNT(*), 2)     AS denial_rate_pct
FROM fact_claims;


-- QUERY B | Denial rate by payer (who denies the most?).
-- Ordered worst-first so the problem payers surface at the top.
SELECT
    d.payer_name,
    COUNT(*)                                            AS total_claims,
    SUM(c.denial_flag)                                  AS denied_claims,
    ROUND(100.0 * SUM(c.denial_flag) / COUNT(*), 2)     AS denial_rate_pct
FROM fact_claims c
JOIN dim_payer d ON c.payer_key = d.payer_key
GROUP BY d.payer_name
ORDER BY denial_rate_pct DESC;


-- QUERY C | Top denial reasons (why are claims denied?).
-- Filters to denied claims only, then ranks the reason codes.
SELECT
    denial_reason,
    COUNT(*)                                            AS denial_count,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1)  AS pct_of_denials
FROM fact_claims
WHERE denial_flag = 1
  AND denial_reason IS NOT NULL
  AND TRIM(denial_reason) <> ''
GROUP BY denial_reason
ORDER BY denial_count DESC;