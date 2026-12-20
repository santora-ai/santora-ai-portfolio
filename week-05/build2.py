import sqlite3

conn = sqlite3.connect('../week-04/shop.db')
cur = conn.cursor()

#1 Sale totals 
query1 = """
SELECT COUNT(*) AS products,
    SUM(units_sold) AS total_units, 
    SUM(price * units_sold) AS total_revenue, 
    AVG(price * units_sold) AS avg_revenue
FROM sales
"""

cur.execute(query1)
print(cur.fetchone())

#2 Revenue by category
query2 = """
SELECT categories.name AS category, 
    SUM(sales.price * sales.units_sold) AS revenue 
FROM sales 
JOIN categories ON sales.category_id = categories.id 
GROUP BY categories.name
"""

cur.execute(query2)
rows = cur.fetchall()

for row in rows: 
    print(row)

#3 Top products by revenue
query3 = """
SELECT product, price * units_sold AS revenue
FROM sales
ORDER BY revenue DESC
"""

cur.execute(query3)
print(cur.fetchall())

#4 Products beating the average 
query4 = """
SELECT product, price * units_sold AS revenue
FROM sales
WHERE price * units_sold > (
    SELECT AVG(price * units_sold) FROM sales
)
ORDER BY revenue DESC
"""

cur.execute(query4)
print(cur.fetchall())

#5 Running total
query5 = """
SELECT product, price * units_sold AS revenue,
        SUM(price * units_sold) OVER (ORDER BY product) AS running_total
FROM sales
ORDER BY product
"""

cur.execute(query5)
print(cur.fetchall())

#6 Inventory on hand vs units sold
query6 = """
SELECT sales.product, inventory.quantity AS on_hand, sales.units_sold
FROM sales
JOIN inventory ON sales.product = inventory.product
ORDER BY sales.product
"""

cur.execute(query6)
print(cur.fetchall())

