
import psycopg
from getpass import getpass

password = getpass("Enter PostgreSQL password: ")

conn = psycopg.connect(
    host="localhost",
    dbname="postgres",
    user="postgres",
    password=password,
    port="5432"
)

cur = conn.cursor()

while True:

    print("\n===== HOSPITAL MANAGEMENT SYSTEM =====")

    print("1. Display all patients")
    print("2. Display selected patient details")
    print("3. Patients age greater than 25")
    print("4. Display patients in descending age order")
    print("5. Display total, average, maximum and minimum age")
    print("6. Count patients by gender")
    print("7. Gender having more than one patient")
    print("8. INNER JOIN patients and appointments")
    print("9. INNER JOIN patients, appointments and doctors")
    print("10. LEFT JOIN patients and appointments")
    print("11. Patients without appointments")
    print("12. RIGHT JOIN patients and appointments")
    print("13. FULL OUTER JOIN patients and appointments")
    print("14. PostgreSQL version")
    print("15. Current database")
    print("16. Current user")
    print("0. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        cur.execute("SELECT * FROM patients;")

    elif choice == "2":
        cur.execute("""
        SELECT patient_name, age, gender
        FROM patients;
        """)

    elif choice == "3":
        cur.execute("""
        SELECT *
        FROM patients
        WHERE age > 25;
        """)

    elif choice == "4":
        cur.execute("""
        SELECT *
        FROM patients
        ORDER BY age DESC;
        """)

    elif choice == "5":
        cur.execute("""
        SELECT COUNT(*), AVG(age), MAX(age), MIN(age)
        FROM patients;
        """)

    elif choice == "6":
        cur.execute("""
        SELECT gender, COUNT(*)
        FROM patients
        GROUP BY gender;
        """)

    elif choice == "7":
        cur.execute("""
        SELECT gender, COUNT(*)
        FROM patients
        GROUP BY gender
        HAVING COUNT(*) > 1;
        """)

    elif choice == "8":
        cur.execute("""
        SELECT patient_name, reason
        FROM patients
        INNER JOIN appointments
        ON patients.patient_id = appointments.patient_id;
        """)

    elif choice == "9":
        cur.execute("""
        SELECT patient_name, reason, doctor_name
        FROM patients
        INNER JOIN appointments
        ON patients.patient_id = appointments.patient_id
        INNER JOIN doctors
        ON appointments.doctor_id = doctors.doctor_id;
        """)

    elif choice == "10":
        cur.execute("""
        SELECT patient_name, reason
        FROM patients
        LEFT JOIN appointments
        ON patients.patient_id = appointments.patient_id;
        """)

    elif choice == "11":
        cur.execute("""
        SELECT patient_name
        FROM patients
        LEFT JOIN appointments
        ON patients.patient_id = appointments.patient_id
        WHERE appointments.patient_id IS NULL;
        """)

    elif choice == "12":
        cur.execute("""
        SELECT patient_name, reason
        FROM patients
        RIGHT JOIN appointments
        ON patients.patient_id = appointments.patient_id;
        """)

    elif choice == "13":
        cur.execute("""
        SELECT patient_name, reason
        FROM patients
        FULL OUTER JOIN appointments
        ON patients.patient_id = appointments.patient_id;
        """)

    elif choice == "14":
        cur.execute("SELECT version();")

    elif choice == "15":
        cur.execute("SELECT current_database();")

    elif choice == "16":
        cur.execute("SELECT current_user;")

    elif choice == "0":
        break

    else:
        print("Invalid choice. Please try again.")
        continue

    records = cur.fetchall()

    for row in records:
        print(row)

cur.close()
conn.close()

print("Database connection closed.")
