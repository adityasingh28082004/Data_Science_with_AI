
from db_connection import create_connection

conn = create_connection()

if conn:
    cursor = conn.cursor()

    cursor.execute(
           "select * from customers"
        )
    customers = cursor.fetchall()
    for customer in customers :
     print(customer)


    cursor.close()
    conn.close()
