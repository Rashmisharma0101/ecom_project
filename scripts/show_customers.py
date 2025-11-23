import sqlite3

conn = sqlite3.connect("../db/ecommerce.db")

cur = conn.cursor()

cur.execute("select * from customers;")

rows  = cur.fetchall()

print("customer_list")

for row in rows:
    print(row)
    
conn.close()