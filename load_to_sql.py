"""
Week 2: Load CSV into SQLite for portfolio-ready SQL analysis.
This creates a proper database that mimics a production data warehouse.
"""
import sqlite3
import csv

CSV_PATH = r'c:\Users\deepa\OneDrive - Hult Students\Desktop\Agent Google Antigravity\portfolio-project\raw-data\product_sales_dataset_final.csv'
DB_PATH = r'c:\Users\deepa\OneDrive - Hult Students\Desktop\Agent Google Antigravity\portfolio-project\sales_analysis.db'

print("Creating SQLite database...")
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Create table with clean column names
cursor.execute('''
    CREATE TABLE IF NOT EXISTS sales (
        order_id INTEGER,
        order_date TEXT,
        customer_name TEXT,
        city TEXT,
        state TEXT,
        region TEXT,
        country TEXT,
        category TEXT,
        sub_category TEXT,
        product_name TEXT,
        quantity INTEGER,
        unit_price REAL,
        revenue REAL,
        profit REAL
    )
''')

# Load CSV data
with open(CSV_PATH, 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    header = [h.strip() for h in next(reader)]
    
    rows_loaded = 0
    batch = []
    for row in reader:
        clean_row = [v.strip() for v in row]
        batch.append(clean_row)
        rows_loaded += 1
        
        if len(batch) >= 10000:
            cursor.executemany(
                'INSERT INTO sales VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
                batch
            )
            batch = []
    
    if batch:
        cursor.executemany(
            'INSERT INTO sales VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)',
            batch
        )

conn.commit()

# Verify
cursor.execute('SELECT COUNT(*) FROM sales')
count = cursor.fetchone()[0]
print("Loaded {:,} rows into sales_analysis.db".format(count))

# Create useful indexes for fast querying
cursor.execute('CREATE INDEX IF NOT EXISTS idx_region ON sales(region)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_category ON sales(category)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_order_date ON sales(order_date)')
cursor.execute('CREATE INDEX IF NOT EXISTS idx_sub_category ON sales(sub_category)')
conn.commit()
print("Created indexes for fast queries.")

conn.close()
print("Done! Database ready at: portfolio-project/sales_analysis.db")
