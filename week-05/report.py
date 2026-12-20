import sqlite3

conn = sqlite3.connect('../week-04/shop.db')
cur = conn.cursor()

query = """
SELECT categories.name, SUM(sales.price * sales.units_sold) AS revenue
FROM sales
JOIN categories ON sales.category_id = categories.id
GROUP BY categories.name
"""
# Average product
cur.execute(query)
rows = cur.fetchall()

for row in rows: 
    print(row)

# Which products beat the average product 
cur.execute("SELECT AVG(price * units_sold) FROM sales")
print(cur.fetchone())

query2 = """
SELECT product, price * units_sold AS revenue
FROM sales
WHERE price * units_sold > (
    SELECT AVG(price * units_sold) FROM sales
)
ORDER BY revenue DESC
"""

cur.execute(query2)
rows = cur.fetchall()

for row in rows: 
    print(row)

# Running Sum
query3 = """
SELECT product, price * units_sold AS revenue, 
    SUM(price * units_sold) OVER (ORDER BY product) AS running_total
FROM sales
ORDER BY product
"""

cur.execute(query3)
rows = cur.fetchall()

for row in rows: 
    print(row)