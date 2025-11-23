import sqlite3

conn = sqlite3.connect("../db/ecommerce.db")

cur = conn.cursor()

cur.execute("select * from orders;")

rows  = cur.fetchall()

print("order_list")

for row in rows:
    print(row)
    
conn.close()