import sqlite3

conn = sqlite3.connect("../db/ecommerce.db")
print("Connection OK!")
conn.close()
