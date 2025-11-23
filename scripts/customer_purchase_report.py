import sqlite3

conn = sqlite3.connect("../db/ecommerce.db")

cur = conn.cursor()

query = """select customers.name, orders.order_id, products.name as product_name, order_items.quantity, products.price, orders.order_date, (products.price * order_items.quantity) as total_amount
from customers join orders
on customers.customer_id = orders.customer_id
join order_items on orders.order_id = order_items.order_id
join products on products.product_id  = order_items.product_id
order by orders.order_date desc 
"""

cur.execute(query)

rows  = cur.fetchall()

for row in rows:
    customer, order_id, product, date, qty, price, total = row
    print(f"{customer} ordered {product} X {qty} on {date} | rs {total}")
    
    conn.close()