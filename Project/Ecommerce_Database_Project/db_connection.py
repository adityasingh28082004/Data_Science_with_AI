
import psycopg

def create_connection():

    try:
        conn = psycopg.connect(
            host="localhost",
            dbname="ecommerce_db",
            user="postgres",
            password="Aditya@8718",
            port="5432"
        )

        print("Database connected successfully!")

        return conn

    except Exception as e:
        print("Error connecting to database:", e)

        return None
