# Healthcare Revenue Operations Analytics Platform

End-to-end healthcare revenue operations analytics project using SQL, Power BI, DAX, Power Query, and a star-schema data model.

This project analyzes claim performance, payer behavior, denial risk, IDR outcomes, accounts receivable exposure, and marketing efficiency through an executive-ready Power BI dashboard.

---

## Repository Structure

Folder | Contents
--- | ---
assets/screenshots | contains dashboard screenshots and preview images
dashboard | contains the Power BI dashboard file
data | contains source and warehouse data files
docs | contains supporting documentation and data dictionary
sql | contains SQL scripts, queries, views, and validation logic
scripts | contains Python and data processing scripts

---

## Healthcare RevOps Analytics

End-to-end analytics for a simulated healthcare revenue cycle operation using a warehouse-style model, SQL queries, Power BI reporting, and drillthrough dashboards.

- **Data Preparation:** clean and organize claims, payments, IDR, AR aging, and marketing data.
- **Data Quality:** validate totals, missing values, duplicate records, payer mappings, and date relationships.
- **Dimensional Modeling:** build fact and dimension tables for claims, payments, IDR, AR, marketing, calendar, payer, provider, and collector data.
- **KPI Development:** create Power BI measures for billed, allowed, collected, denial rate, net collection rate, AR aging, IDR win rate, and cost per lead.
- **Power BI Dashboard:** create executive and operational pages with KPI cards, slicers, charts, tables, navigation, and drillthrough pages.
- **Business Storytelling:** explain revenue leakage, denial root causes, payer risk, dispute recovery, AR exposure, and marketing efficiency.

---

## Table of Contents

- [Project Background](#project-background)
- [Executive Summary](#executive-summary)
  - [Revenue Performance](#revenue-performance)
  - [Denial Analysis](#denial-analysis)
  - [IDR Performance](#idr-performance)
  - [Accounts Receivable](#accounts-receivable)
  - [Marketing Performance](#marketing-performance)
- [Drillthrough Pages](#drillthrough-pages)
- [Recommendations](#recommendations)
- [Data Model](#data-model)
- [Dashboard Preview](#dashboard-preview)
- [Tech Stack](#tech-stack)
- [Assumptions and Caveats](#assumptions-and-caveats)

---

## Project Background

Healthcare revenue cycle teams often manage claims, payments, denials, payer follow-up, dispute outcomes, and open accounts receivable across multiple systems. Without a unified reporting layer, it becomes difficult to identify where revenue is delayed, denied, under-collected, or still sitting in aging AR.

This project was created to simulate a professional healthcare revenue operations analytics environment. It brings together claims, payment, IDR, AR aging, and marketing data into a structured reporting model and Power BI dashboard.

The dashboard is designed to help stakeholders answer key questions:

- How much revenue was billed, allowed, and collected?
- Which payers create the highest denial and collection risk?
- Which denial reasons create the largest financial exposure?
- How effective is IDR at recovering additional reimbursement?
- Where is AR concentrated by aging bucket and payer?
- Which marketing channels and campaigns generate leads most efficiently?

---

## Executive Summary

The Executive Summary page provides a high-level view of the organization’s revenue operations performance.

It highlights total claims, billed charges, collected revenue, denial rate, and IDR win rate. The page also includes trend and payer-level visuals to quickly identify where revenue performance is strong or weak.

Key focus areas:

- Overall collected revenue
- Claim volume
- Denial rate
- IDR win rate
- Billed vs collected revenue by payer
- Denial risk by payer
- Monthly collection trend

The Executive Summary acts as the main landing page for leadership and portfolio reviewers.

---

### Revenue Performance

The Revenue Performance page explains how revenue moves from billed charges to actual collections.

It focuses on the revenue flow:

**Billed → Adjustments → Allowed → Uncollected → Collected**

Key metrics and visuals include:

- Total Billed
- Total Allowed
- Total Collected
- Net Collection Rate
- Revenue Leakage Waterfall
- Net Collection Rate by Payer
- Collected Revenue by Month

This page helps show where revenue leakage occurs and which payers contribute most to collection gaps.

---

### Denial Analysis

The Denial Analysis page focuses on claim denial behavior and operational root causes.

Key metrics and visuals include:

- Denial Rate
- Denied Claims
- Charges at Risk
- Top Denial Reason
- Denials by Reason
- Denial Rate by Payer
- Denial Trend by Month

This page helps identify which denial reasons and payers should be prioritized for workflow improvement, documentation review, and payer follow-up.

---

### IDR Performance

The IDR Performance page analyzes Independent Dispute Resolution outcomes.

Key metrics and visuals include:

- IDR Win Rate
- Additional Reimbursement
- Decided Cases
- Total IDR Cases
- IDR Win Rate by Payer
- Dispute Outcomes
- Additional Reimbursement by Payer

This page shows how dispute outcomes vary by payer and how much additional reimbursement is recovered through the IDR process.

---

### Accounts Receivable

The Accounts Receivable page focuses on open balance risk and aging exposure.

Key metrics and visuals include:

- Total AR
- Average Days Outstanding
- AR in 120+ Days
- Open Claims
- AR by Aging Bucket
- AR Balance by Payer
- AR Aging Detail by Payer

This page helps identify which payers and aging buckets require follow-up attention.

---

### Marketing Performance

The Marketing Performance page analyzes lead generation and campaign efficiency.

Key metrics and visuals include:

- Total Spend
- Total Leads
- Blended Cost per Lead
- Best Channel
- Cost per Lead by Channel
- Spend vs Leads by Channel
- Cost per Lead by Campaign

This page connects marketing spend to lead output and identifies which campaigns are most efficient.

---

## Drillthrough Pages

The report includes hidden drillthrough pages that allow users to right-click a visual and open a detailed explanation page.

### Payer Deep Dive

The Payer Deep Dive page explains payer-level performance across revenue, denials, IDR, and AR.

It includes:

- Total Billed
- Total Collected
- Denial Rate
- Net Collection Rate
- Total AR
- IDR Win Rate
- Revenue Leakage Waterfall
- Denials by Reason
- IDR Outcomes
- AR by Aging Bucket
- Dynamic payer insight panel

---

### Denial Reason Deep Dive

The Denial Reason Deep Dive page explains the operational impact of a selected denial reason.

It includes:

- Denied Claims
- Denial Rate
- Charges at Risk
- Top Payer
- Denied Claims by Payer
- Charges at Risk by Payer
- Denial Trend by Month
- Denied Claim Details
- Dynamic root-cause insight panel

---

### IDR Deep Dive

The IDR Deep Dive page explains a selected IDR outcome such as IDR Won, IDR Lost, Pending, Negotiation, or No IDR.

It includes:

- IDR Cases
- Additional Collected
- Additional Owed
- Outstanding Balance
- Average Determination Days
- Top Payer
- IDR Cases by Payer
- Additional Collected by Payer
- IDR Case Details
- Dynamic IDR insight panel

---

### Campaign Deep Dive

The Campaign Deep Dive page explains campaign-level marketing performance.

It includes:

- Total Spend
- Total Leads
- Cost per Lead
- Channel Average CPL
- CPL vs Channel Average
- Campaign Channel
- Spend and Leads by Month
- Cost per Lead Trend
- Campaign vs Channel Benchmark
- Campaign Activity Detail
- Dynamic campaign recommendation panel

---

## Recommendations

### 0–30 days: Quick wins

- Prioritize payers with high denial rates and high AR exposure.
- Review the top denial reasons and create payer-specific correction workflows.
- Flag claims moving into older AR buckets before they become long-aged balances.
- Reallocate follow-up effort toward payers with high outstanding balance and low net collection rate.
- Review IDR cases with high additional owed and unresolved outstanding balances.

### 31–60 days: Workflow improvement

- Standardize denial prevention workflows for the most frequent denial categories.
- Improve documentation and authorization checks before claim submission.
- Create payer-specific reporting for recurring denial and collection issues.
- Build operational review routines around AR aging, IDR outcomes, and payer performance.
- Use drillthrough pages to support weekly performance reviews.

### 61–90 days: Institutionalize reporting

- Automate recurring revenue cycle reporting through Power BI scheduled refresh.
- Publish dashboard pages to Power BI Service for stakeholder access.
- Document DAX measures, SQL logic, table relationships, and validation rules.
- Expand the model with additional operational KPIs such as collector productivity, provider-level trends, and claim submission timing.
- Create standardized dashboard templates for future reporting use cases.

---

## Data Model

The project uses a star-schema style reporting model.

### Fact Tables

Table | Description
--- | ---
fact_claims | claim-level billing, status, denial, charge, and allowed amount data
fact_payments | payment, adjustment, write-off, and collection activity
fact_idr | IDR case outcomes, additional owed, collected amounts, and determination timing
fact_claim_aging | AR balance snapshots by payer, provider, facility, and aging bucket
fact_marketing | marketing spend, impressions, clicks, leads, and campaign activity

### Dimension Tables

Table | Description
--- | ---
dim_calendar | date, year, month, quarter, and fiscal calendar fields
dim_payer | payer name, payer type, and payer classification
dim_provider | provider attributes
dim_patient | patient-level identifiers
dim_facility | facility or office-level attributes
dim_cpt | procedure code attributes
dim_collector | collector or user assignment details
dim_aging_bucket | custom aging bucket order for AR visuals
dim_idr_status | custom IDR status order for dispute outcome visuals

---

## Dashboard Preview

### Executive Summary

![Executive Summary](assets/screenshots/executive-summary.png)

### Revenue Performance

![Revenue Performance](assets/screenshots/revenue-performance.png)

### Denial Analysis

![Denial Analysis](assets/screenshots/denial-analysis.png)

### IDR Performance

![IDR Performance](assets/screenshots/idr-performance.png)

### Accounts Receivable

![Accounts Receivable](assets/screenshots/accounts-receivable.png)

### Marketing Performance

![Marketing Performance](assets/screenshots/marketing-performance.png)

### Drillthrough Pages

![Payer Deep Dive](assets/screenshots/payer-deep-dive.png)

![Denial Reason Deep Dive](assets/screenshots/denial-reason-deep-dive.png)

![IDR Deep Dive](assets/screenshots/idr-deep-dive.png)

![Campaign Deep Dive](assets/screenshots/campaign-deep-dive.png)

---

## Tech Stack

Layer | Tools and Libraries
--- | ---
Data Storage | SQLite / warehouse-style relational model
Data Preparation | SQL, Python, Power Query
Data Modeling | Star schema, fact tables, dimension tables, relationships
Dashboard Development | Power BI Desktop
Calculations | DAX measures, dynamic labels, conditional formatting
Validation | SQL queries, Excel checks, reconciliation logic
Documentation | GitHub README, screenshots, data dictionary

---

## Power BI Features Used

- KPI cards
- Slicers
- Navigation buttons
- Drillthrough pages
- Back buttons
- Dynamic insight panels
- Conditional formatting
- Custom color measures
- DAX text measures
- Bar charts
- Line charts
- Waterfall-style revenue visuals
- Detail tables
- Hidden report pages

---

## Key DAX Measures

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

The report also includes dynamic narrative measures for payer, denial reason, IDR, and campaign drillthrough pages.

---

## Assumptions and Caveats

### Simulated Data

- This project uses simulated and de-identified healthcare revenue cycle data.
- The dashboard is designed for portfolio demonstration and does not contain real patient, payer, or production financial data.
- Values should be interpreted as analytical examples rather than live operational results.

### Data Quality

- Missing or unknown date values may appear as Unknown and are filtered from trend visuals where appropriate.
- Aging buckets are sorted using a custom dimension table to maintain the correct order.
- IDR statuses are managed through a custom status dimension to keep outcomes consistently ordered.
- Totals are validated against the underlying warehouse tables where possible.

### Reporting Logic

- Denial rate is calculated from denied claims divided by total claims.
- Net collection rate is calculated from collected amount divided by allowed amount.
- AR aging focuses on open balance distribution by aging bucket.
- IDR win rate is calculated using decided cases only.
- Campaign cost per lead is calculated from marketing spend divided by leads.

---

## Project Purpose

This project was created to demonstrate practical analytics skills for Power BI Developer, SQL Developer, BI Analyst, and Data Analyst roles.

It highlights the ability to:

- Understand business requirements
- Build a clean analytical data model
- Write and validate SQL logic
- Create DAX KPIs and dynamic measures
- Design executive-ready dashboards
- Build drillthrough pages for deeper analysis
- Explain operational performance clearly
- Translate raw data into business recommendations

---

## Author

**Gab / Patrick Gabriel Sanchez**  
Data Analyst | Power BI Developer | SQL | Excel | Healthcare Revenue Operations Analytics