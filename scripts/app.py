# can add customers, products, place orders, generate reports — all inside a single application.

import sqlite3
conn = sqlite3.connect("../db/ecommerce.db")

cur = conn.cursor()

def add_customer():
    name = input("enter customer name")
    email = input("enter email: ")
    
    try:
        cur.execute("Insert into customers (name, email) values(?, ?)", (name, email))
        conn.commit()
        print("Customer added sucessfully")
        
    except Exception as e:
        print("Error",e)
        
        
def add_product():
    name = input("enter product name")
    category =input("enter product category")
    price = int(input("enter product price"))
    
    try:
        cur.execute("Insert into products (name, category, price) values(?, ?, ?)", (name, category, price))
        conn.commit()
        print("product added sucessfully")
        
    except Exception as e:
        print("Error",e)
    
    
def place_order():
    customer_id = input("enter customer_id")
    order_date = input("enter order_date")
    
    
    cur.execute("Insert into orders(customer_id, order_date) values(?, ?)", (customer_id, order_date))
    conn.commit()
    
    order_id = cur.lastrowid
    print("order created with ID", order_id)


    while True:
        product_id = int(input("product ID:"))
        qty = int(input("Quantity"))
        
        cur.execute("Insert into order_items (order_id, product_id, quantity) values(?, ?, ?)", (order_id, product_id, qty))
        
        conn.commit()
        
        more = input("Add more items(y /n)")
        if more.lower() !=  "y":
            break
        
        
    print("Order successfully placed")
       
        
def view_customers():
    cur.execute("Select * from customers")
    rows = cur.fetchall()
    
    for row in rows:
        print(row)
        
def view_orders():
    cur.execute("select * from orders")
    rows = cur.fetchall()
    
    for row in rows:
        print(row)
        
        
def purchase_report():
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
        print(row)
        
import pandas as pd
def export_report_csv():
    query = """
        SELECT 
        c.name AS customer_name,
        o.order_id,
        o.order_date,
        p.name AS product_name,
        oi.quantity,
        p.price,
        (oi.quantity * p.price) AS total_amount
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        JOIN order_items oi ON o.order_id = oi.order_id
        JOIN products p ON oi.product_id = p.product_id
        ORDER BY o.order_date DESC;
        """

    df = pd.read_sql(query, conn)
    df.to_csv("../exports/purchase_report.csv", index=False)

    print("CSV exported successfully to /exports/purchase_report.csv")



def customer_name_search():
    customer_id = int(input("Enter customer_id"))
    query = "Select * from customers where customer_id = ?"
    cur.execute(query, (customer_id,))
    row = cur.fetchone()
    
    if row:
        print(row)
        
    else:
        print("No customer found")
        
                
def total_revenue():
    query = """ select sum(order_amount) as total_revenue from orders"""
    cur.execute(query)
    result = cur.fetchone()[0]
    
    print("Total revenue is", result)
    
    
    
def top_5_customers():
    query = """ select customer_id, sum(order_amount) as revenue_customer from orders
    group by customer_id order by sum(order_amount) desc limit 5"""
    cur.execute(query)
    rows = cur.fetchall()
    
    for row in rows:
        print(row)
    

def menu():
    while True:
        print("\n--- ECOM APP MENU ---")
        print("1. Add Customer")
        print("2. Add Product")
        print("3. Place Order")
        print("4. View Customers")
        print("5. View Orders")
        print("6. Customer Purchase Report")
        print("7. Export csv")
        print("8. Search Customer Name")
        print("9. Total Revenue Analytics")
        print("10. Top 5 Customers")
        print("11. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_customer()
        elif choice == "2":
            add_product()
        elif choice == "3":
            place_order()
        elif choice == "4":
            view_customers()
        elif choice == "5":
            view_orders()
        elif choice == "6":
            purchase_report()
        elif choice == "7": 
            export_report_csv()
        elif choice == "8": 
            customer_name_search()
        elif choice == "9": 
            total_revenue()
        elif choice == "10": 
            top_5_customers()
        elif choice == "11":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")
   

menu()
conn.close()