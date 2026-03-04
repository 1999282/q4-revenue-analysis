# Q4 Revenue Analysis: Is Seasonal Growth Profitable?

> An end-to-end data analytics project analyzing 200,000 transactions across 4 US regions to determine whether the predictable Q4 revenue spike (driven by holiday demand) actually translates to sustainable profit growth — or if it masks deeper margin inefficiencies.

![Dashboard Overview](screenshots/dashboard_overview.png)

---

## Executive Summary

**Q4 revenue surges +139% over Q3** — but profit margins remain flat at 22.2% (±0.3%). This 2-year analysis of 200K transactions reveals the spike is entirely **volume-driven** (order count triples in November), not pricing power. While the East region leads revenue at $45M, the South region presents a $12M+ growth opportunity with the highest margins (23.6%) and lowest penetration. Electronics — despite generating the largest tickets ($1,100+) — operates at dangerously thin 14% margins vs 34% for Accessories, creating a portfolio risk if demand shifts.

---

## Project Background

**Business Context:** A national retailer operates across 4 US regions, selling products in Electronics, Home & Furniture, Clothing & Apparel, and Accessories. Management observes a dramatic Q4 revenue spike each year but lacks clarity on whether this seasonal growth is profitable or simply inflates top-line numbers.

**Stakeholder Questions:**

1. Is the Q4 revenue spike driven by volume or pricing power?
2. Which regions and categories contribute most to Q4 profitability?
3. Are there margin risks hiding behind strong revenue numbers?

**Tools Used:**

| Tool | Purpose |
|------|---------|
| **Python** | Data profiling, cleaning, ETL pipeline |
| **SQL (SQLite)** | Exploratory analysis — 8 queries following SCAN framework |
| **Power BI** | Dashboard prototype (.pbix file included) |
| **HTML/JS/Chart.js** | Interactive dashboard with live filtering |

---

## Data Structure

**Source:** Product Sales Dataset 2023-2024 (Kaggle)

| Attribute | Detail |
|-----------|--------|
| Rows | 200,000 transactions |
| Time Range | Jan 2023 – Dec 2024 |
| Regions | East, West, Centre, South |
| Categories | 4 categories, 19 sub-categories |
| Key Metrics | Revenue, Profit, Quantity, Unit Price |
| Null Values | None (clean dataset) |

**Data Pipeline:**

```
Raw CSV (200K rows)
  → Python profiling & cleaning
    → SQLite database (indexed)
      → SQL analysis (8 SCAN queries)
        → Power BI-ready CSVs (5 exports)
          → Interactive Dashboard
```

---

## Insights Deep Dive

### 1. Q4 Spike is Volume-Driven, Not Price

November revenue reaches **$13.9M** — 3× the monthly average of $4.5M. However, Average Order Value stays flat at ~$712 across all quarters, confirming the spike is driven by **order volume** (holiday demand), not pricing leverage.

| Quarter | Revenue | Orders | AOV | Margin |
|---------|---------|--------|-----|--------|
| Q1 | $25.4M | 37,300 | $714 | 22.3% |
| Q2 | $27.7M | 39,800 | $714 | 22.2% |
| Q3 | $27.0M | 38,100 | $713 | 22.1% |
| Q4 | $62.3M | 84,800 | $711 | 22.1% |

**So What:** Flat AOV means the business has no pricing power during peak demand — a missed monetization opportunity.

---

### 2. South Region: Highest Margins, Lowest Revenue

![Dashboard Insights](screenshots/dashboard_insights.png)

| Region | Revenue | Margin | Orders | Gap vs East |
|--------|---------|--------|--------|-------------|
| East | $45.0M | 20.5% | 57K | — |
| West | $36.2M | 22.9% | 55K | -$8.8M |
| Centre | $36.1M | 22.4% | 50K | -$8.9M |
| South | $25.1M | **23.6%** | 38K | **-$19.9M** |

**So What:** South generates 44% less revenue than East despite having the highest margins. This signals **under-investment in marketing**, not a demand problem. Each $1 spent acquiring South customers yields more profit than East customers.

---

### 3. Electronics: Revenue Giant, Margin Laggard

| Category | Revenue | Margin | Risk Level |
|----------|---------|--------|------------|
| Electronics | $57.5M | **14.0%** | 🔴 High |
| Home & Furniture | $47.7M | 23.5% | 🟢 Low |
| Clothing & Apparel | $27.1M | 32.5% | 🟢 Low |
| Accessories | $10.1M | **34.0%** | 🟢 Low |

**So What:** Electronics drives 40% of revenue but contributes only 24% of profit. A 5% demand shift toward Accessories would improve margins by $4M+ annually without growing the top line.

---

## Recommendations

| # | Action | Expected Impact | Priority |
|---|--------|----------------|----------|
| 1 | **Invest in South region marketing Q3** to capture high-margin demand before the Q4 spike | +$5-8M revenue at 23.6% margin | High |
| 2 | **Bundle Electronics with Accessories** at checkout to lift blended margin from 14% toward 20%+ | +$4M profit annually | High |
| 3 | **Pre-stock inventory by Oct 1** — the 2-year Nov surge pattern is predictable and should be anticipated | Reduce stockout risk, capture ~$2M in lost sales | Medium |
| 4 | **A/B test Q4 pricing** — flat AOV during peak demand suggests room for 3-5% price increase | +$1.8M revenue at zero variable cost | Medium |

---

## Caveats & Assumptions

> **Why this section matters:** Per Christine Jiang's framework, documenting limitations demonstrates real-world analytical maturity — the #1 differentiator between junior and senior analysts.

1. **Synthetic Dataset** — This data is synthetically generated. While patterns are realistic (seasonal spikes, regional variation), results should not be used for actual business decisions.

2. **No Customer-Level Data** — Cannot perform cohort analysis, CLV calculations, or churn modeling. The "volume-driven" conclusion would be stronger with customer-level repeat purchase data.

3. **No Marketing Spend Data** — The South region recommendation assumes under-investment in marketing, but without actual spend data, we cannot confirm the ROI differential.

4. **Margin Uniformity** — Profit margins are suspiciously stable (22.1-22.3%) across quarters. In real retail, Q4 typically has promotional pricing that compresses margins. This dataset may not capture promotional effects.

5. **No Inventory Data** — The pre-stocking recommendation is directional. Real implementation requires warehouse capacity analysis and carrying cost calculations.

---

## Repository Structure

```
portfolio-project/
├── README.md                      ← You are here
├── dashboard.html                 ← Interactive dashboard (open in browser)
├── Q4_Executive_Dark_Theme.json   ← Power BI custom theme
├── load_to_sql.py                 ← ETL: CSV → SQLite
├── sql_analysis.py                ← 8 SQL queries (SCAN framework)
├── export_for_powerbi.py          ← SQLite → Power BI CSVs
├── raw-data/
│   └── product_sales_dataset.csv  ← Source data (200K rows)
├── powerbi-data/
│   ├── sales_cleaned.csv
│   ├── monthly_summary.csv
│   ├── regional_summary.csv
│   ├── category_summary.csv
│   └── q4_comparison.csv
└── screenshots/
    ├── dashboard_overview.png
    └── dashboard_insights.png
```

---

## How to Run

1. **View the Dashboard:** Open `dashboard.html` in any browser — no install needed
2. **Run the SQL Analysis:**

   ```bash
   python load_to_sql.py          # Load data into SQLite
   python sql_analysis.py         # Run 8 analytical queries
   python export_for_powerbi.py   # Export Power BI-ready CSVs
   ```

3. **Power BI:** Open the `.pbix` file in Power BI Desktop (Feb 2026+)

---

*Built with SQL · Python · Power BI · Chart.js | Data: Product Sales Dataset 2023-2024*
