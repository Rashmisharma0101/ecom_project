import sqlite3
import os
db_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "db", "ecommerce.db"))
conn = sqlite3.connect(db_path)
print("Using DB:", db_path)

cur = conn.cursor()

# CREATE TABLES

cur.execute("""
                create table if not exists products
                (   
                product_id integer PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                category TEXT,
                price Real NOT NULL
                )
            """
            )

cur.execute("""
                create table if not exists customers
                (   
                customer_id integer PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT unique not null
                )
            """
            )

cur.execute("""
                create table if not exists orders
                (   
                order_id integer PRIMARY KEY AUTOINCREMENT,
                customer_id integer,
                order_date text,
                Foreign key(customer_id) references customers(customer_id)
                )
            """
            )

cur.execute("""
                create table if not exists order_items
                (   
                order_item_id integer PRIMARY KEY AUTOINCREMENT,
                order_id integer,
                product_id integer,
                quantity integer,
                Foreign key(order_id) references orders(order_id),
                Foreign key(product_id) references products(product_id)
                )
            """
            )

conn.commit()
conn.close()
print("Tables created successfully!")



