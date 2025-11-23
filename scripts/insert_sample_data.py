import sqlite3

conn = sqlite3.connect("../db/ecommerce.db")

cur = conn.cursor()

cur.execute("INSERT INTO products (name, category, price) VALUES ('Laptop', 'Electronics', 65000)")
cur.execute("INSERT INTO products (name, category, price) VALUES ('Mobile Phone', 'Electronics', 15000)")
cur.execute("INSERT INTO products (name, category, price) VALUES ('Shoes', 'Fashion', 2000)")

# Insert sample customers
cur.execute("INSERT INTO customers (name, email) VALUES ('Ravi Kumar', 'ravi@example.com')")
cur.execute("INSERT INTO customers (name, email) VALUES ('Anita Sharma', 'anita@example.com')")

# Insert sample orders
cur.execute("INSERT INTO orders (customer_id, order_date) VALUES (1, '2025-11-23')")
cur.execute("INSERT INTO orders (customer_id, order_date) VALUES (2, '2025-11-23')")

# Insert sample order items
cur.execute("INSERT INTO order_items (order_id, product_id, quantity) VALUES (1, 1, 1)")
cur.execute("INSERT INTO order_items (order_id, product_id, quantity) VALUES (1, 3, 2)")
cur.execute("INSERT INTO order_items (order_id, product_id, quantity) VALUES (2, 2, 1)")

conn.commit()
conn.close()

print("Sample data inserted successfully!")
