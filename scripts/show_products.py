import sqlite3

conn = sqlite3.connect("../db/ecommerce.db")

cur = conn.cursor()

cur.execute("select * from products;")

rows  = cur.fetchall()

print("product_list")

for row in rows:
    print(row)
    
conn.close()
