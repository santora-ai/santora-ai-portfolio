import sqlite3

conn = sqlite3.connect('shop.db')
cur = conn.cursor()

cur.execute('''
    CREATE TABLE IF NOT EXISTS sales (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    product TEXT NOT NULL,
    price REAL NOT NULL,
    units_sold INTEGER NOT NULL,
    category_id INTEGER
)''')

rows = [
    ("Framed print", 10.00, 2, 1),
    ("Cake Stand", 15.00, 1, 2),
    ("Cake Tower", 35.00, 3, 2),
    ("Ornaments", 5.00, 10, 3)
]

cur.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_sales_product_price_units ON sales (product, price, units_sold)")
cur.executemany('INSERT OR IGNORE INTO sales (product, price, units_sold, category_id) VALUES (?, ?, ?, ?)', rows)
cur.execute("""
CREATE TABLE IF NOT EXISTS categories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")
cur.execute("CREATE TABLE IF NOT EXISTS inventory (product TEXT PRIMARY KEY, quantity INTEGER NOT NULL)")
cur.executemany('INSERT OR IGNORE INTO inventory (product, quantity) VALUES (?, ?)', [("Framed print", 6), ("Cake Stand", 4), ("Cake Tower", 2), ("Ornaments", 25)])
cur.executemany('INSERT OR IGNORE INTO categories (id, name) VALUES (?, ?)', [(1, "Frames"), (2, "Cake Stands"), (3, "Seasonal")])
conn.commit()
print("Rows in table:", cur.execute('SELECT COUNT(*) FROM sales').fetchone()[0])
conn.close()