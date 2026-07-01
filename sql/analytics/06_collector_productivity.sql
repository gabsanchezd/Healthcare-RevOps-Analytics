-- =====================================================================
-- 06_collector_productivity.sql
-- Phase 5 - Analytics: collections team productivity.
-- Background: collectors chase unpaid claims (calls, appeals, follow-ups).
-- Managers track productivity to balance workloads and reward performance.
--
-- Two complementary views:
--   A) EFFORT - activity volume from the work queue (how hard they work).
--   B) BOOK OF BUSINESS - value of claims assigned to each collector.
-- Note: this dataset records collector ACTIVITY (touches), not dollars
-- recovered per collector, so productivity here is effort + assigned value.
-- =====================================================================

-- QUERY A | Collector work effort (from the work queue).
-- total_touches = total follow-up actions; avg_touches_per_claim shows
-- how many attempts a claim needs before resolution (higher = harder book
-- or less efficient - worth a manager's attention).
SELECT
    c.collector_id,
    c.collector_status,
    COUNT(*)                            AS activities,
    COUNT(DISTINCT a.claim_id)          AS distinct_claims_worked,
    SUM(a.touches)                      AS total_touches,
    ROUND(1.0 * SUM(a.touches) / COUNT(DISTINCT a.claim_id), 2)
                                        AS avg_touches_per_claim
FROM fact_collector_activity a
JOIN dim_collector c ON a.collector_key = c.collector_key
GROUP BY c.collector_id, c.collector_status
ORDER BY total_touches DESC;


-- QUERY B | Collector book of business (value of assigned claims).
-- How much billed/allowed value each collector is responsible for. Pairs
-- with Query A: a collector with high assigned value but low touches may
-- be under-working their book.
SELECT
    c.collector_id,
    COUNT(*)                            AS claims_assigned,
    ROUND(SUM(f.charge_amount), 2)      AS total_billed_assigned,
    ROUND(SUM(f.allowed_amount), 2)     AS total_allowed_assigned
FROM fact_claims f
JOIN dim_collector c ON f.collector_key = c.collector_key
GROUP BY c.collector_id
ORDER BY total_billed_assigned DESC;


-- QUERY C | Activity mix (what kind of work fills the queue).
-- Breakdown of activity types across the whole team - shows whether time
-- goes to calls, appeals, or follow-ups.
SELECT
    activity_type,
    COUNT(*)                            AS activity_count,
    SUM(touches)                        AS total_touches,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 1) AS pct_of_activity
FROM fact_collector_activity
WHERE activity_type IS NOT NULL AND TRIM(activity_type) <> ''
GROUP BY activity_type
ORDER BY activity_count DESC;