import sqlite3

conn = sqlite3.connect('shop.db')
cur = conn.cursor()

print("sales:", cur.execute('SELECT COUNT(*) FROM sales').fetchone()[0])
print("categories:", cur.execute('SELECT COUNT(*) FROM categories').fetchone()[0])
print("inventory:", cur.execute('SELECT COUNT(*) FROM inventory').fetchone()[0])

conn.close()