
from db_connection import create_connection


def create_tables():

    conn = create_connection()

    if conn:

        cur = conn.cursor()

        try:

          
            cur.execute("""
                CREATE TABLE customers (
                    customer_id INTEGER PRIMARY KEY,
                    customer_name VARCHAR(100) NOT NULL,
                    email VARCHAR(100) UNIQUE,
                    phone VARCHAR(15),
                    city VARCHAR(50),
                    state VARCHAR(50)
                );
            """)

          
            cur.execute("""
                CREATE TABLE categories (
                    category_id INTEGER PRIMARY KEY,
                    category_name VARCHAR(100) NOT NULL UNIQUE
                );
            """)

            
            cur.execute("""
                CREATE TABLE products (
                    product_id INTEGER PRIMARY KEY,
                    product_name VARCHAR(100) NOT NULL,
                    category_id INTEGER REFERENCES categories(category_id),
                    price NUMERIC(10,2) NOT NULL CHECK (price >= 0),
                    stock_quantity INTEGER DEFAULT 0 CHECK (stock_quantity >= 0)
                );
            """)

         
            cur.execute("""
                CREATE TABLE orders (
                    order_id INTEGER PRIMARY KEY,
                    customer_id INTEGER REFERENCES customers(customer_id),
                    order_date DATE NOT NULL,
                    order_status VARCHAR(30)
                );
            """)

           
            cur.execute("""
                CREATE TABLE order_items (
                    order_item_id INTEGER PRIMARY KEY,
                    order_id INTEGER REFERENCES orders(order_id),
                    product_id INTEGER REFERENCES products(product_id),
                    quantity INTEGER NOT NULL CHECK (quantity > 0),
                    unit_price NUMERIC(10,2) NOT NULL CHECK (unit_price >= 0)
                );
            """)

            cur.execute("""
                CREATE TABLE payments (
                    payment_id INTEGER PRIMARY KEY,
                    order_id INTEGER REFERENCES orders(order_id),
                    payment_method VARCHAR(30),
                    amount NUMERIC(10,2) NOT NULL CHECK (amount >= 0),
                    payment_status VARCHAR(30),
                    payment_date DATE
                );
            """)

            conn.commit()

            print("All six tables created successfully!")

        except Exception as e:

            conn.rollback()
            print("Error creating tables:", e)

        finally:

            cur.close()
            conn.close()
            print("Database connection closed.")


create_tables()
