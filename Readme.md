# Healthcare Revenue Operations Analytics Platform

A Power BI and SQL portfolio project designed to analyze healthcare revenue cycle performance across claims, payments, denials, IDR outcomes, accounts receivable aging, and marketing efficiency.

This project was built to demonstrate end-to-end analytics capability: from data modeling and KPI development to executive dashboard design, drillthrough analysis, and business storytelling.

The goal is not only to show a dashboard, but to show how operational healthcare data can be turned into clear, decision-ready insights for leadership, finance, and revenue cycle teams.

---

## Repository Structure

Folder | Contents
--- | ---
assets/screenshots | Dashboard screenshots used in this README
dashboard | Power BI `.pbix` report file
data | Source files and SQLite warehouse database
sql | SQL scripts, queries, and validation logic
scripts | Python and data processing scripts
docs | Supporting notes, documentation, and project references

---

## Project Overview

Healthcare revenue operations teams often need to understand where revenue is delayed, denied, under-collected, or still sitting in aging AR. This project simulates that business environment and turns multiple operational datasets into a clean reporting model and Power BI dashboard.

The dashboard helps answer practical business questions:

- How much revenue was billed, allowed, and collected?
- Which payers create the highest denial and collection risk?
- Which denial reasons create the largest financial exposure?
- How effective is IDR in recovering additional reimbursement?
- Where is AR aging risk concentrated?
- Which marketing channels and campaigns produce leads most efficiently?

This project highlights my ability to combine technical analysis with business context, build stakeholder-ready dashboards, and communicate insights in a way that supports decision-making.

---

## Hiring Manager Snapshot

This project demonstrates experience in:

- Building a Power BI dashboard from a structured data model
- Creating DAX measures for revenue, denials, AR, IDR, and marketing KPIs
- Designing executive summary pages and operational detail pages
- Building drillthrough pages for deeper investigation
- Using SQL and data validation logic to support reporting accuracy
- Translating raw data into clear business recommendations
- Presenting analytics in a clean, professional GitHub portfolio format

---

## Table of Contents

- [Healthcare Revenue Operations Analytics Platform](#healthcare-revenue-operations-analytics-platform)
  - [Repository Structure](#repository-structure)
  - [Project Overview](#project-overview)
  - [Hiring Manager Snapshot](#hiring-manager-snapshot)
  - [Table of Contents](#table-of-contents)
  - [Executive Summary](#executive-summary)
  - [Revenue Performance](#revenue-performance)
  - [Denial Analysis](#denial-analysis)
  - [IDR Performance](#idr-performance)
  - [Accounts Receivable](#accounts-receivable)
  - [Marketing Performance](#marketing-performance)
  - [Drillthrough Pages](#drillthrough-pages)
    - [Payer Deep Dive](#payer-deep-dive)
    - [Denial Reason Deep Dive](#denial-reason-deep-dive)
    - [IDR Deep Dive](#idr-deep-dive)
    - [Campaign Deep Dive](#campaign-deep-dive)
  - [Recommendations](#recommendations)
    - [Short-Term Priorities](#short-term-priorities)
    - [Operational Improvements](#operational-improvements)
    - [Long-Term Enhancements](#long-term-enhancements)
  - [Data Model](#data-model)
    - [Fact Tables](#fact-tables)
    - [Dimension Tables](#dimension-tables)
  - [Tech Stack](#tech-stack)
  - [Power BI Features Used](#power-bi-features-used)
  - [Key Measures](#key-measures)
  - [Why This Project Matters](#why-this-project-matters)
  - [Assumptions and Caveats](#assumptions-and-caveats)
  - [Project Purpose](#project-purpose)
  - [Author](#author)

---

## Executive Summary

![Executive Summary](assets/screenshots/executive-summary.png)

The Executive Summary page gives leadership a fast view of revenue health, claim volume, denial risk, and IDR performance.

This page was designed to answer the first question most stakeholders ask:  
**“Are we collecting effectively, and where are the biggest risks?”**

Key visuals include:

- Collected Revenue by Month
- Denial Rate by Payer
- Billed vs Collected by Payer

This page demonstrates executive dashboard design, KPI prioritization, and the ability to summarize complex operations into a clear leadership view.

---

## Revenue Performance

![Revenue Performance](assets/screenshots/revenue-performance.png)

The Revenue Performance page shows how revenue moves from billed charges to allowed amounts, adjustments, uncollected balances, and final collections.

This page highlights the revenue leakage story by showing where expected revenue is reduced or not fully collected.

Key visuals include:

- Revenue Leakage Waterfall
- Net Collection Rate by Payer
- Collected Revenue by Month

This section demonstrates revenue analysis, payer comparison, collection performance reporting, and the ability to explain financial movement from gross charges to actual collections.

---

## Denial Analysis

![Denial Analysis](assets/screenshots/denial-analysis.png)

The Denial Analysis page identifies which denial reasons and payers are creating the most operational and financial risk.

Instead of only showing denied claim counts, this page connects denial activity to business impact through charges at risk and payer-level denial performance.

Key visuals include:

- Denials by Reason
- Denial Rate by Payer
- Denial Trend by Month

This page demonstrates root-cause analysis, operational reporting, and the ability to turn denial data into action-focused insights.

---

## IDR Performance

![IDR Performance](assets/screenshots/idr-performance.png)

The IDR Performance page analyzes dispute outcomes and additional reimbursement recovery.

This page helps stakeholders understand how often IDR cases are won, how much additional reimbursement is recovered, and which payers have stronger or weaker dispute outcomes.

Key visuals include:

- IDR Win Rate by Payer
- Dispute Outcomes
- Additional Reimbursement by Payer

This section demonstrates KPI development for specialized healthcare workflows, payer performance analysis, and recovery-focused reporting.

---

## Accounts Receivable

![Accounts Receivable](assets/screenshots/accounts-receivable.png)

The Accounts Receivable page focuses on open balance risk and aging exposure.

This page helps identify where unpaid balances are concentrated, which payers require follow-up, and how much AR sits in older aging buckets.

Key visuals include:

- AR by Aging Bucket
- AR Balance by Payer
- AR Aging Detail by Payer

This page demonstrates aging analysis, payer-level risk reporting, and the ability to create follow-up-focused operational dashboards.

---

## Marketing Performance

![Marketing Performance](assets/screenshots/marketing-performance.png)

The Marketing Performance page connects campaign spend to lead generation efficiency.

This page compares channels and campaigns using spend, leads, blended cost per lead, and best-performing marketing sources.

Key visuals include:

- Cost per Lead by Channel
- Spend vs Leads by Channel
- Cost per Lead by Campaign

This section demonstrates marketing analytics, campaign efficiency analysis, and the ability to compare business performance across multiple channels.

---

## Drillthrough Pages

The report includes hidden drillthrough pages that allow users to right-click a visual and investigate a specific payer, denial reason, IDR status, or campaign.

These pages were added to make the dashboard more interactive and analytical. Instead of stopping at summary metrics, users can move from “what happened” to “why it happened.”

---

### Payer Deep Dive

![Payer Deep Dive](assets/screenshots/payer-deep-dive.png)

The Payer Deep Dive page explains payer-level performance across revenue, denials, IDR, and AR.

It helps determine whether a payer issue is mainly driven by denial risk, collection gaps, aging balances, or dispute outcomes.

Key visuals include:

- Revenue Leakage Waterfall
- IDR Outcomes
- Denials by Reason
- AR by Aging Bucket
- Dynamic payer insight panel

This page demonstrates drillthrough design, payer segmentation, and cross-functional analysis across multiple business areas.

---

### Denial Reason Deep Dive

![Denial Reason Deep Dive](assets/screenshots/denial-reason-deep-dive.png)

The Denial Reason Deep Dive page explains the operational impact of a selected denial reason.

It identifies which payers contribute most to that denial issue and how much financial risk is tied to the denial category.

Key visuals include:

- Denied Claims by Payer
- Denial Trend by Month
- Charges at Risk by Payer
- Denied Claim Details
- Dynamic denial insight panel

This page demonstrates the ability to investigate operational root causes and provide evidence behind dashboard-level metrics.

---

### IDR Deep Dive

![IDR Deep Dive](assets/screenshots/idr-deep-dive.png)

The IDR Deep Dive page reviews a selected IDR outcome such as IDR Won, IDR Lost, Pending, Negotiation, or No IDR.

It explains dispute volume, recovery value, outstanding balance, payer contribution, and determination timing.

Key visuals include:

- IDR Cases by Payer
- Additional Collected by Payer
- IDR Trend by Month
- IDR Case Details
- Dynamic IDR insight panel

This page demonstrates advanced drillthrough logic, dynamic filtering, and detailed performance analysis for dispute resolution workflows.

---

### Campaign Deep Dive

![Campaign Deep Dive](assets/screenshots/campaign-deep-dive.png)

The Campaign Deep Dive page reviews the performance of a selected marketing campaign.

It compares campaign cost per lead against the channel average and provides a recommendation based on efficiency.

Key visuals include:

- Spend and Leads by Month
- Cost per Lead Trend
- Campaign vs Channel Benchmark
- Campaign Activity Detail
- Dynamic campaign insight panel

This page demonstrates marketing performance analysis, benchmark comparison, and recommendation-driven reporting.

---

## Recommendations

### Short-Term Priorities

- Review payers with high denial rates and high AR exposure.
- Prioritize denial reasons with the largest charge impact.
- Monitor claims moving into older AR buckets.
- Review IDR cases with high outstanding balances.
- Compare campaign-level CPL against channel benchmarks before increasing spend.

### Operational Improvements

- Standardize payer-specific denial workflows.
- Improve front-end documentation and authorization checks.
- Use drillthrough pages during weekly revenue cycle reviews.
- Track IDR recovery and unresolved balances by payer.
- Reallocate marketing budget toward efficient campaigns with strong lead output.

### Long-Term Enhancements

- Publish the report to Power BI Service.
- Automate scheduled refreshes.
- Add more operational KPIs such as collector productivity and claim submission timing.
- Expand the model with forecasting or predictive risk scoring.
- Document business rules, DAX logic, and validation steps.

---

## Data Model

The project uses a star-schema style model with fact and dimension tables.

### Fact Tables

Table | Description
--- | ---
fact_claims | Claim-level billing, status, denial, charge, and allowed amount data
fact_payments | Payment, adjustment, write-off, and collection activity
fact_idr | IDR outcomes, additional owed, additional collected, and determination timing
fact_claim_aging | AR balance snapshots by payer, provider, facility, and aging bucket
fact_marketing | Marketing spend, impressions, clicks, leads, and campaign activity

### Dimension Tables

Table | Description
--- | ---
dim_calendar | Date, year, month, quarter, and fiscal calendar fields
dim_payer | Payer name, payer type, and payer classification
dim_provider | Provider details
dim_patient | Patient-level identifiers
dim_facility | Facility or office attributes
dim_cpt | Procedure code details
dim_collector | Collector or user assignment details
dim_aging_bucket | Custom aging bucket order for AR visuals
dim_idr_status | Custom IDR status order for dispute outcome visuals

---

## Tech Stack

Layer | Tools Used
--- | ---
Data Storage | SQLite
Data Preparation | SQL, Python, Power Query
Data Modeling | Star schema, fact tables, dimension tables
Dashboard Development | Power BI Desktop
Calculations | DAX measures and dynamic text measures
Validation | SQL checks, Excel reconciliation, Power BI totals
Documentation | GitHub README and dashboard screenshots

---

## Power BI Features Used

- KPI cards
- Slicers
- Page navigation buttons
- Drillthrough pages
- Back buttons
- Dynamic insight panels
- Conditional formatting
- Custom color measures
- DAX text narratives
- Bar charts
- Line charts
- Waterfall visuals
- Detail tables
- Hidden report pages

---

## Key Measures

Examples of measures created in this project include:

- Total Claims
- Total Billed
- Total Allowed
- Total Collected
- Collection Rate
- Net Collection Rate
- Denied Claims
- Denial Rate %
- Charges at Risk
- IDR Win Rate %
- IDR Decided Cases
- Additional Reimbursement
- Total AR
- AR in 120+ Days
- Average Days Outstanding
- Total Spend
- Total Leads
- Cost per Lead
- Campaign CPL vs Channel Average

---

## Why This Project Matters

This dashboard reflects the type of reporting work needed in real business environments: connecting data quality, operational metrics, financial outcomes, and stakeholder communication.

The project shows that I can work beyond basic charts by building a complete analytics workflow that includes:

- Understanding the business problem
- Structuring the data model
- Creating reliable measures
- Designing clean visuals
- Building drillthrough analysis
- Explaining insights in plain business language
- Turning dashboards into decision-support tools

---

## Assumptions and Caveats

This project uses simulated and de-identified healthcare revenue cycle data for portfolio demonstration purposes.

Important notes:

- The dashboard is not connected to live patient, payer, or production financial data.
- Some date values may appear as unknown and are filtered from trend visuals where needed.
- AR aging is based on simulated snapshot logic.
- IDR win rate is calculated using decided cases only.
- Campaign cost per lead is calculated as spend divided by leads.
- The project is intended to demonstrate analytics, reporting, data modeling, and dashboard storytelling skills.

---

## Project Purpose

This project was created to demonstrate practical skills for Data Analyst, BI Analyst, Power BI Developer, and SQL-focused analytics roles.

It highlights my ability to build a full analytics solution that is technical enough for data teams and clear enough for business stakeholders.

Core skills demonstrated:

- Power BI dashboard development
- SQL-based analysis and validation
- DAX KPI development
- Data modeling
- Revenue cycle analytics
- Drillthrough report design
- Dashboard storytelling
- Business recommendation writing
- GitHub project documentation

---

## Author

**Gab / Patrick Gabriel Sanchez**  
Data Analyst | Power BI Developer | SQL | Excel | Healthcare Revenue Operations Analytics