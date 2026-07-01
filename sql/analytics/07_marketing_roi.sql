-- =====================================================================
-- 07_marketing_roi.sql
-- Phase 5 - Analytics: marketing channel efficiency.
-- Business question: which ad channels and campaigns spend efficiently -
-- lowest cost per lead, best click-through?
--
-- KEY MODELING POINT: ctr and cpl are RATIOS and were deliberately NOT
-- stored in fact_marketing (ratios are non-additive - you cannot sum or
-- average them correctly). We recompute them here from the additive base
-- measures (spend, impressions, clicks, leads). NULLIF(...,0) guards
-- against division by zero when a row has no clicks/impressions/leads.
-- =====================================================================

-- QUERY A | Channel efficiency (Google vs Meta vs Bing).
SELECT
    channel,
    ROUND(SUM(spend), 2)                                    AS total_spend,
    SUM(impressions)                                        AS impressions,
    SUM(clicks)                                             AS clicks,
    SUM(leads)                                              AS leads,
    ROUND(100.0 * SUM(clicks) / NULLIF(SUM(impressions), 0), 2)
                                                            AS ctr_pct,
    ROUND(SUM(spend) / NULLIF(SUM(clicks), 0), 2)           AS cost_per_click,
    ROUND(SUM(spend) / NULLIF(SUM(leads), 0), 2)            AS cost_per_lead
FROM fact_marketing
GROUP BY channel
ORDER BY total_spend DESC;


-- QUERY B | Top campaigns by cost per lead (most efficient first).
-- HAVING filters to campaigns that actually produced leads, so cost_per_lead
-- is meaningful. This is where you decide which campaigns to scale or cut.
SELECT
    channel,
    campaign_name,
    ROUND(SUM(spend), 2)                                    AS total_spend,
    SUM(leads)                                              AS leads,
    ROUND(SUM(spend) / NULLIF(SUM(leads), 0), 2)            AS cost_per_lead
FROM fact_marketing
GROUP BY channel, campaign_name
HAVING SUM(leads) > 0
ORDER BY cost_per_lead ASC;


-- QUERY C | Monthly spend and lead trend (are we improving over time?).
-- Joins to dim_calendar to roll daily rows up to month - shows whether
-- cost per lead is trending down (good) or up (spend getting less efficient).
SELECT
    cal.year,
    cal.month,
    cal.month_name,
    ROUND(SUM(m.spend), 2)                                  AS total_spend,
    SUM(m.leads)                                            AS leads,
    ROUND(SUM(m.spend) / NULLIF(SUM(m.leads), 0), 2)        AS cost_per_lead
FROM fact_marketing m
JOIN dim_calendar cal ON m.activity_date_key = cal.date_key
WHERE m.activity_date_key <> -1
GROUP BY cal.year, cal.month, cal.month_name
ORDER BY cal.year, cal.month;