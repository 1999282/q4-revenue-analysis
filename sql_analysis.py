"""
==========================================================
  WEEK 2: EXPLORATORY DATA ANALYSIS (SQL)
  Business Question: "Is Q4's 139% revenue spike driven 
  by genuinely profitable growth, or volume-driven 
  margin erosion?"
==========================================================
  Using Christine Jiang's SCAN Framework:
  S - Stakeholder goals (understand Q4 spike quality)
  C - Columns (region, category, time, revenue, profit)
  A - Aggregates (revenue, AOV, margin %, profit)
  N - Notable segments (underperforming regions, categories)
==========================================================
"""
import sqlite3

DB_PATH = r'c:\Users\deepa\OneDrive - Hult Students\Desktop\Agent Google Antigravity\portfolio-project\sales_analysis.db'
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()


def run_query(title, sql):
    """Run a SQL query and print formatted results."""
    print("\n" + "=" * 70)
    print("  " + title)
    print("=" * 70)
    print("\nSQL:")
    print(sql.strip())
    print("\nResults:")
    cursor.execute(sql)
    cols = [d[0] for d in cursor.description]
    rows = cursor.fetchall()
    
    # Print header
    fmt = "  " + " | ".join("{:<20}" for _ in cols)
    print(fmt.format(*cols))
    print("  " + "-" * (22 * len(cols)))
    
    for row in rows:
        formatted = []
        for val in row:
            if isinstance(val, float):
                formatted.append("${:,.2f}".format(val) if abs(val) > 1 else "{:.2f}%".format(val))
            else:
                formatted.append(str(val))
        print(fmt.format(*formatted))
    print()
    return rows


# ──────────────────────────────────────────────────────────
# QUERY 1: Quarterly Revenue, Profit, Margin, AOV
# Purpose: Is Q4 growth PROFITABLE or margin-destroying?
# ──────────────────────────────────────────────────────────
run_query(
    "QUERY 1: Quarterly Performance — Revenue vs Profit Margin",
    """
    SELECT 
        CASE 
            WHEN SUBSTR(order_date, 1, 2) IN ('01','02','03') THEN SUBSTR(order_date, 7, 2) || '-Q1'
            WHEN SUBSTR(order_date, 1, 2) IN ('04','05','06') THEN SUBSTR(order_date, 7, 2) || '-Q2'
            WHEN SUBSTR(order_date, 1, 2) IN ('07','08','09') THEN SUBSTR(order_date, 7, 2) || '-Q3'
            ELSE SUBSTR(order_date, 7, 2) || '-Q4'
        END AS quarter,
        COUNT(*) AS total_orders,
        ROUND(SUM(revenue), 2) AS total_revenue,
        ROUND(SUM(profit), 2) AS total_profit,
        ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS profit_margin_pct,
        ROUND(SUM(revenue) / COUNT(*), 2) AS avg_order_value
    FROM sales
    GROUP BY quarter
    ORDER BY quarter
    """
)


# ──────────────────────────────────────────────────────────
# QUERY 2: Q4 Category Breakdown — Which products drive Q4?
# ──────────────────────────────────────────────────────────
run_query(
    "QUERY 2: Q4 Revenue by Category — What Drives the Spike?",
    """
    SELECT 
        category,
        CASE 
            WHEN SUBSTR(order_date, 1, 2) IN ('10','11','12') THEN 'Q4'
            ELSE 'Q1-Q3'
        END AS period,
        COUNT(*) AS orders,
        ROUND(SUM(revenue), 2) AS total_revenue,
        ROUND(SUM(profit), 2) AS total_profit,
        ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct,
        ROUND(SUM(revenue) / COUNT(*), 2) AS aov
    FROM sales
    GROUP BY category, period
    ORDER BY category, period
    """
)


# ──────────────────────────────────────────────────────────
# QUERY 3: Regional Q4 Performance — Is growth even?
# ──────────────────────────────────────────────────────────
run_query(
    "QUERY 3: Q4 Revenue by Region — Who Benefits Most?",
    """
    SELECT 
        region,
        CASE 
            WHEN SUBSTR(order_date, 1, 2) IN ('10','11','12') THEN 'Q4'
            ELSE 'Q1-Q3'
        END AS period,
        COUNT(*) AS orders,
        ROUND(SUM(revenue), 2) AS total_revenue,
        ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct,
        ROUND(SUM(revenue) / COUNT(*), 2) AS aov
    FROM sales
    GROUP BY region, period
    ORDER BY region, period
    """
)


# ──────────────────────────────────────────────────────────
# QUERY 4: South Region Deep-Dive — Why underperforming?
# ──────────────────────────────────────────────────────────
run_query(
    "QUERY 4: South Region Category Mix vs East (Top Region)",
    """
    SELECT 
        region,
        category,
        COUNT(*) AS orders,
        ROUND(SUM(revenue), 2) AS revenue,
        ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct,
        ROUND(SUM(revenue) / COUNT(*), 2) AS aov
    FROM sales
    WHERE region IN ('South', 'East')
    GROUP BY region, category
    ORDER BY region, revenue DESC
    """
)


# ──────────────────────────────────────────────────────────
# QUERY 5: Top 10 Sub-Categories by Revenue
# ──────────────────────────────────────────────────────────
run_query(
    "QUERY 5: Top 10 Sub-Categories by Revenue",
    """
    SELECT 
        sub_category,
        category,
        COUNT(*) AS orders,
        ROUND(SUM(revenue), 2) AS total_revenue,
        ROUND(SUM(profit), 2) AS total_profit,
        ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct,
        ROUND(SUM(revenue) / COUNT(*), 2) AS aov
    FROM sales
    GROUP BY sub_category
    ORDER BY total_revenue DESC
    LIMIT 10
    """
)


# ──────────────────────────────────────────────────────────
# QUERY 6: Bottom 5 Sub-Categories (Potential Problem Areas)
# ──────────────────────────────────────────────────────────
run_query(
    "QUERY 6: Bottom 5 Sub-Categories by Profit Margin",
    """
    SELECT 
        sub_category,
        category,
        COUNT(*) AS orders,
        ROUND(SUM(revenue), 2) AS total_revenue,
        ROUND(SUM(profit), 2) AS total_profit,
        ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct
    FROM sales
    GROUP BY sub_category
    ORDER BY margin_pct ASC
    LIMIT 5
    """
)


# ──────────────────────────────────────────────────────────
# QUERY 7: Monthly Trend — Visualize the seasonal pattern
# ──────────────────────────────────────────────────────────
run_query(
    "QUERY 7: Monthly Revenue Trend (for Power BI line chart)",
    """
    SELECT 
        '20' || SUBSTR(order_date, 7, 2) || '-' || SUBSTR(order_date, 1, 2) AS year_month,
        COUNT(*) AS orders,
        ROUND(SUM(revenue), 2) AS revenue,
        ROUND(SUM(profit), 2) AS profit,
        ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct
    FROM sales
    GROUP BY year_month
    ORDER BY year_month
    """
)


# ──────────────────────────────────────────────────────────
# QUERY 8: AOV Decomposition — Is Q4 growth from
# higher prices or more volume?
# ──────────────────────────────────────────────────────────
run_query(
    "QUERY 8: Q4 vs Non-Q4 — Volume vs Price Decomposition",
    """
    SELECT 
        CASE 
            WHEN SUBSTR(order_date, 1, 2) IN ('10','11','12') THEN 'Q4'
            ELSE 'Non-Q4'
        END AS period,
        COUNT(*) AS total_orders,
        ROUND(AVG(quantity), 2) AS avg_quantity,
        ROUND(AVG(unit_price), 2) AS avg_unit_price,
        ROUND(AVG(revenue), 2) AS avg_revenue_per_order,
        ROUND(SUM(revenue), 2) AS total_revenue,
        ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct
    FROM sales
    GROUP BY period
    """
)


conn.close()
print("\n[OK] All 8 SQL queries executed successfully!")
print("These queries will be included in the portfolio GitHub README.")
