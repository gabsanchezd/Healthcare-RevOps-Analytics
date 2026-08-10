# Healthcare Revenue Operations Analytics Platform

A full-stack analytics and Power BI portfolio project designed to analyze healthcare revenue cycle performance, payer behavior, claim denials, IDR outcomes, accounts receivable risk, and marketing efficiency.

This project simulates a professional healthcare revenue operations reporting environment, using SQL, Power BI, DAX, Power Query, and dashboard design principles to transform raw operational data into executive-ready business insights.

---

## Project Overview

The goal of this project is to build an end-to-end analytics solution that helps stakeholders understand where revenue is gained, delayed, denied, or lost across the healthcare revenue cycle.

The dashboard answers business questions such as:

- How much revenue was billed, allowed, and collected?
- Which payers have the highest denial rates?
- Which denial reasons create the largest financial risk?
- How effective is IDR in recovering additional reimbursement?
- Where is accounts receivable concentrated?
- Which marketing channels and campaigns generate leads most efficiently?
- Which payers or campaigns need deeper operational review?

The final output is a professional Power BI dashboard with executive summary pages, detailed operational pages, and hidden drillthrough pages for deeper investigation.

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

---

## Key Dashboard Pages

### 1. Executive Summary

Provides a high-level view of overall revenue operations performance.

Key visuals include:

- Total Collected
- Denial Rate
- IDR Win Rate
- Total Claims
- Total Billed
- Collected Revenue by Month
- Denial Rate by Payer
- Billed vs Collected by Payer

This page is designed as the main landing page for executives and stakeholders.

---

### 2. Revenue Performance

Explains how revenue moves from billed charges to actual collections.

Key metrics include:

- Total Billed
- Total Allowed
- Total Collected
- Net Collection Rate
- Revenue Leakage Waterfall
- Net Collection Rate by Payer
- Collected Revenue by Month

This page highlights where revenue leakage occurs through contractual adjustments, uncollected balances, and payer-specific collection gaps.

---

### 3. Denial Analysis

Focuses on claim denial patterns and operational root causes.

Key metrics include:

- Denial Rate
- Denied Claims
- Charges at Risk
- Top Denial Reason
- Denials by Reason
- Denial Rate by Payer
- Denial Trend by Month

This page helps identify which denial reasons and payers are creating the most operational and financial risk.

---

### 4. IDR Performance

Analyzes Independent Dispute Resolution outcomes and recovery performance.

Key metrics include:

- IDR Win Rate
- Additional Reimbursement
- Decided Cases
- Total IDR Cases
- IDR Win Rate by Payer
- Dispute Outcomes
- Additional Reimbursement by Payer

This page shows how much additional reimbursement is recovered and which payers perform better or worse in dispute outcomes.

---

### 5. Accounts Receivable

Highlights open balance risk and aging exposure.

Key metrics include:

- Total AR
- Average Days Outstanding
- AR in 120+ Days
- Open Claims
- AR by Aging Bucket
- AR Balance by Payer
- AR Aging Detail by Payer

This page identifies where unpaid balances are concentrated and which payers require follow-up.

---

### 6. Marketing Performance

Analyzes lead generation and cost efficiency by marketing channel and campaign.

Key metrics include:

- Total Spend
- Total Leads
- Blended Cost per Lead
- Best Channel
- Cost per Lead by Channel
- Spend vs Leads by Channel
- Cost per Lead by Campaign

This page connects marketing investment to lead output and identifies which campaigns are most efficient.

---

## Drillthrough Pages

The dashboard also includes hidden drillthrough pages that allow users to right-click a visual and investigate a specific payer, denial reason, IDR status, or campaign.

### Payer Deep Dive

Explains payer-level performance across revenue, denials, IDR, and AR.

Includes:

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
- Dynamic payer insight narrative

---

### Denial Reason Deep Dive

Explains the operational impact of a selected denial reason.

Includes:

- Denied Claims
- Denial Rate
- Top Payer
- Charges at Risk
- Denied Claims by Payer
- Charges at Risk by Payer
- Denial Trend by Month
- Claim Detail Table
- Dynamic root-cause insight narrative

---

### IDR Deep Dive

Explains a selected IDR outcome such as IDR Won, IDR Lost, Pending, Negotiation, or No IDR.

Includes:

- IDR Cases
- Additional Collected
- Additional Owed
- Outstanding Balance
- Average Determination Days
- Top Payer
- IDR Cases by Payer
- Additional Collected by Payer
- IDR Case Details
- Dynamic IDR insight narrative

---

### Campaign Deep Dive

Explains the performance of a selected marketing campaign.

Includes:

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
- Dynamic campaign recommendation insight

---

## Business Insights Highlighted

Some of the key insights surfaced in the dashboard include:

- Workers Comp and No Fault show higher denial risk compared with other payers.
- Revenue leakage is visible between billed, allowed, and collected amounts.
- A large portion of open AR is concentrated in the oldest aging bucket.
- IDR recovers meaningful additional reimbursement but outcomes vary by payer.
- Google Ads is the strongest marketing channel based on cost per lead.
- Drillthrough pages help explain the “why” behind each major metric.

---

## Tools and Technologies Used

- **Power BI Desktop** — dashboard development and data visualization
- **DAX** — KPI measures, dynamic labels, conditional formatting, drillthrough logic
- **Power Query** — data cleaning, transformation, and model preparation
- **SQL / SQLite** — data modeling, query development, and warehouse-style structure
- **Excel** — validation, reconciliation, and source data review
- **Python** — data generation, transformation support, and project scripting
- **GitHub** — project documentation and version control

---

## Data Model

The project uses a star-schema style model with fact and dimension tables.

Main fact tables include:

- `fact_claims`
- `fact_payments`
- `fact_idr`
- `fact_claim_aging`
- `fact_marketing`

Main dimension tables include:

- `dim_calendar`
- `dim_payer`
- `dim_provider`
- `dim_patient`
- `dim_facility`
- `dim_cpt`
- `dim_collector`
- `dim_aging_bucket`
- `dim_idr_status`

This model supports relationships across claim activity, payments, payer performance, aging balances, dispute outcomes, and marketing performance.

---

## Key Measures Created

Examples of DAX measures used in the report include:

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

The report also includes dynamic text measures for executive insights, payer explanations, denial root-cause narratives, IDR status interpretation, and campaign recommendations.

---

## Dashboard Design Features

The Power BI report includes:

- Executive-style KPI cards
- Dark theme dashboard layout
- Slicers for year, month, payer, and platform
- Conditional color formatting
- Teal, red, and gray performance indicators
- Drillthrough pages
- Back buttons
- Hidden detail pages
- Dynamic insight panels
- User-friendly page navigation
- Clean chart subtitles and business-focused labels

---

## Repository Structure

```text
Healthcare RevOps Analytics
│
├── README.md
│
├── assets
│   └── screenshots
│       ├── executive-summary.png
│       ├── revenue-performance.png
│       ├── denial-analysis.png
│       ├── idr-performance.png
│       ├── accounts-receivable.png
│       ├── marketing-performance.png
│       ├── payer-deep-dive.png
│       ├── denial-reason-deep-dive.png
│       ├── idr-deep-dive.png
│       └── campaign-deep-dive.png
│
├── dashboard
│   └── healthcare-revops-dashboard.pbix
│
├── data
│   └── warehouse
│       └── rcm_warehouse.db
│
├── sql
│   └── queries
│
└── scripts
    └── data_processing