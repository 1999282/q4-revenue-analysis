"""
Export data from SQLite to Power BI-ready CSV files.
These files will be imported directly into Power BI Desktop.
"""
import sqlite3
import csv
import os

DB_PATH = r'c:\Users\deepa\OneDrive - Hult Students\Desktop\Agent Google Antigravity\portfolio-project\sales_analysis.db'
EXPORT_DIR = r'c:\Users\deepa\OneDrive - Hult Students\Desktop\Agent Google Antigravity\portfolio-project\powerbi-data'

os.makedirs(EXPORT_DIR, exist_ok=True)
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()


def export_query(filename, sql):
    filepath = os.path.join(EXPORT_DIR, filename)
    cursor.execute(sql)
    cols = [d[0] for d in cursor.description]
    rows = cursor.fetchall()
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(cols)
        writer.writerows(rows)
    
    print("Exported {} ({:,} rows)".format(filename, len(rows)))


# 1. Main cleaned dataset with proper date formatting
export_query('sales_cleaned.csv', """
    SELECT 
        order_id,
        CASE 
            WHEN LENGTH(SUBSTR(order_date, 7, 2)) = 2 
            THEN '20' || SUBSTR(order_date, 7, 2) || '-' || SUBSTR(order_date, 1, 2) || '-' || SUBSTR(order_date, 4, 2)
            ELSE order_date
        END AS order_date_formatted,
        customer_name,
        city,
        state,
        region,
        category,
        sub_category,
        product_name,
        quantity,
        unit_price,
        revenue,
        profit,
        ROUND(profit * 100.0 / NULLIF(revenue, 0), 2) AS profit_margin_pct,
        CASE 
            WHEN SUBSTR(order_date, 1, 2) IN ('01','02','03') THEN 'Q1'
            WHEN SUBSTR(order_date, 1, 2) IN ('04','05','06') THEN 'Q2'
            WHEN SUBSTR(order_date, 1, 2) IN ('07','08','09') THEN 'Q3'
            ELSE 'Q4'
        END AS quarter,
        '20' || SUBSTR(order_date, 7, 2) AS year
    FROM sales
""")

# 2. Monthly summary for trend chart
export_query('monthly_summary.csv', """
    SELECT 
        '20' || SUBSTR(order_date, 7, 2) || '-' || SUBSTR(order_date, 1, 2) AS year_month,
        '20' || SUBSTR(order_date, 7, 2) AS year,
        SUBSTR(order_date, 1, 2) AS month,
        COUNT(*) AS orders,
        SUM(quantity) AS units_sold,
        ROUND(SUM(revenue), 2) AS revenue,
        ROUND(SUM(profit), 2) AS profit,
        ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct,
        ROUND(SUM(revenue) / COUNT(*), 2) AS aov
    FROM sales
    GROUP BY year_month
    ORDER BY year_month
""")

# 3. Regional performance summary
export_query('regional_summary.csv', """
    SELECT 
        region,
        COUNT(*) AS total_orders,
        SUM(quantity) AS units_sold,
        ROUND(SUM(revenue), 2) AS total_revenue,
        ROUND(SUM(profit), 2) AS total_profit,
        ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct,
        ROUND(SUM(revenue) / COUNT(*), 2) AS aov,
        COUNT(DISTINCT state) AS states_covered,
        COUNT(DISTINCT city) AS cities_covered
    FROM sales
    GROUP BY region
    ORDER BY total_revenue DESC
""")

# 4. Category performance summary
export_query('category_summary.csv', """
    SELECT 
        category,
        sub_category,
        COUNT(*) AS orders,
        SUM(quantity) AS units_sold,
        ROUND(SUM(revenue), 2) AS revenue,
        ROUND(SUM(profit), 2) AS profit,
        ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct,
        ROUND(SUM(revenue) / COUNT(*), 2) AS aov
    FROM sales
    GROUP BY category, sub_category
    ORDER BY revenue DESC
""")

# 5. Q4 vs Non-Q4 comparison by category and region
export_query('q4_comparison.csv', """
    SELECT 
        region,
        category,
        CASE 
            WHEN SUBSTR(order_date, 1, 2) IN ('10','11','12') THEN 'Q4'
            ELSE 'Q1-Q3'
        END AS period,
        COUNT(*) AS orders,
        ROUND(SUM(revenue), 2) AS revenue,
        ROUND(SUM(profit), 2) AS profit,
        ROUND(SUM(profit) * 100.0 / SUM(revenue), 2) AS margin_pct,
        ROUND(SUM(revenue) / COUNT(*), 2) AS aov
    FROM sales
    GROUP BY region, category, period
    ORDER BY region, category, period
""")

conn.close()
print("\nAll Power BI data exports complete!")
print("Files saved to: portfolio-project/powerbi-data/")
