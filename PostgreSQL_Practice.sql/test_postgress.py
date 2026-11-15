import psycopg

conn = psycopg.connect(
    host="localhost",
    dbname="postgres",
    user="postgres",
    password="Aditya@8718",
    port="5432"
)

cur = conn.cursor()

cur.execute("""select p.patient_name, a.appointment_id,a.reason from patients p 
full outer  join appointments a on p.patient_id = a.patient_id

;""" )


records = cur.fetchall()

for row in records:
    print(row)

cur.close()
conn.close()