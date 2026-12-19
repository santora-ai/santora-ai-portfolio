import sqlite3

conn = sqlite3.connect('shop.db')
cur = conn.cursor()

# 1. Everything, cheapest first
for row in cur.execute('SELECT * FROM sales ORDER BY price ASC'):
    print(row)

#2. Only products that sold more than 1 unit
for row in cur.execute('SELECT * FROM sales WHERE units_sold > 1'):
    print(row)

#3. Revenue per product, biggest first 
for row in cur.execute("""SELECT product, price * units_sold AS revenue FROM sales ORDER BY revenue DESC"""):
    print(row)

#4 Any duplicates? (same product, price, and units_sold)
for row in cur.execute("""SELECT product, COUNT(*) AS copies FROM sales GROUP BY product, price, units_sold HAVING COUNT(*) > 1"""):
    print(row)

#5 The whole shop in one row
print(cur.execute("""SELECT COUNT (*) AS products, SUM(units_sold) AS units_sold, SUM(price * units_sold) AS revenue, AVG(price) AS average_price FROM sales""").fetchone())

#6. Products with 'Cake' in the name 
for row in cur.execute("SELECT * FROM sales WHERE product LIKE '%Cake%'"):
    print(row)

#7. Best seller by units - just the champion
print(cur.execute("""SELECT product, MAX(units_sold) AS best_seller FROM sales""").fetchone())

#8. Each sale with its category name (join sales and categories)
for row in cur.execute("""SELECT sales.product, categories.name, SUM(sales.price * sales.units_sold) AS revenue FROM sales JOIN categories ON sales.category_id = categories.id GROUP BY sales.product, categories.name"""):
    print(row)

#9. Revenue per category (join sales and categories, group by category)
for row in cur.execute("""SELECT categories.name AS category, SUM(sales.price * sales.units_sold) AS revenue FROM sales JOIN categories ON sales.category_id = categories.id GROUP BY categories.name"""):
    print(row)

#10. Sold vs unsold products (join sales and inventory, group by product)
for row in cur.execute("""SELECT sales.product, categories.name AS category, inventory.quantity AS unsold, sales.units_sold AS sold FROM sales JOIN categories ON sales.category_id = categories.id JOIN inventory ON sales.product = inventory.product"""):
    print(row)

conn.close()