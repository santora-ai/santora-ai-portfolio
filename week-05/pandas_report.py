import sqlite3
import pandas as pd

conn = sqlite3.connect('../week-04/shop.db')

df = pd.read_sql_query("""
SELECT categories.name AS category,
    SUM(sales.price * sales.units_sold)as revenue
FROM sales
JOIN categories ON sales.category_id = categories.id
GROUP BY categories.name
""", conn)

print(df)
conn.close()

