-- =====================================================================
-- 04_days_in_ar.sql
-- Phase 5 - Analytics: accounts receivable (AR) aging & Days in AR.
-- Business question: how much money is uncollected, how old is it, and
-- on average how long does cash sit before we collect it?
--
-- CRITICAL - SEMI-ADDITIVE MEASURE:
-- fact_claim_aging is a PERIODIC SNAPSHOT. current_balance can be summed
-- across claims WITHIN one snapshot date, but NEVER across snapshot dates
-- (Monday's AR + Tuesday's AR is meaningless). Every query below first
-- pins to the LATEST snapshot with the `latest` CTE.
-- =====================================================================

-- QUERY A | AR aging report at the latest snapshot.
-- The classic view: how much AR sits in each age bucket, and what share.
-- Older buckets (91+) are the worry - the older a balance, the less
-- likely it ever gets collected.
WITH latest AS (SELECT MAX(snapshot_date_key) AS d FROM fact_claim_aging)
SELECT
    a.aging_bucket,
    COUNT(*)                            AS claim_count,
    ROUND(SUM(a.current_balance), 2)    AS ar_balance,
    ROUND(100.0 * SUM(a.current_balance)
          / SUM(SUM(a.current_balance)) OVER (), 1) AS pct_of_ar
FROM fact_claim_aging a
JOIN latest ON a.snapshot_date_key = latest.d
GROUP BY a.aging_bucket
ORDER BY a.aging_bucket;


-- QUERY B | AR by payer at the latest snapshot.
-- Who is sitting on our money, and how old is it per payer? A high
-- avg_days_outstanding for one payer points at a collections problem.
WITH latest AS (SELECT MAX(snapshot_date_key) AS d FROM fact_claim_aging)
SELECT
    d.payer_name,
    COUNT(*)                            AS open_claims,
    ROUND(SUM(a.current_balance), 2)    AS ar_balance,
    ROUND(AVG(a.days_outstanding), 1)   AS avg_days_outstanding
FROM fact_claim_aging a
JOIN latest ON a.snapshot_date_key = latest.d
JOIN dim_payer d ON a.payer_key = d.payer_key
GROUP BY d.payer_name
ORDER BY ar_balance DESC;


-- QUERY C | Days in AR (the headline KPI).
-- Days in AR = total AR balance / average daily charges.
-- It expresses AR as "how many days of billing are currently unpaid."
-- Healthy is roughly 30-50 days; higher means cash is trapped.
WITH latest AS (SELECT MAX(snapshot_date_key) AS d FROM fact_claim_aging),
ar AS (
    SELECT SUM(a.current_balance) AS total_ar
    FROM fact_claim_aging a
    JOIN latest ON a.snapshot_date_key = latest.d
),
charges AS (
    SELECT
        SUM(c.charge_amount) AS total_charges,
        (julianday(MAX(cal.full_date)) - julianday(MIN(cal.full_date)) + 1)
                             AS span_days
    FROM fact_claims c
    JOIN dim_calendar cal ON c.service_date_key = cal.date_key
    WHERE c.service_date_key <> -1
)
SELECT
    ROUND(ar.total_ar, 2)                                        AS total_ar,
    ROUND(charges.total_charges / charges.span_days, 2)          AS avg_daily_charges,
    ROUND(ar.total_ar / (charges.total_charges / charges.span_days), 1)
                                                                 AS days_in_ar
FROM ar, charges;