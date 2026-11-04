from student import student 
from faculty import faculty
from university import University
from course import Course
from payment import UPIPayment, CardPayment
university1 = University("LNCT")
student1 = student("Adi", 26, 101, "Data Science")
student2 = student("Rahul", 23, 102, "Python")
faculty1 = faculty("Rahul", 23, 201, "Python")
course1 = Course("Python Programming", 25000)
university1.add_student(student1)
university1.add_student(student2)
university1.add_faculty(faculty1)
university1.add_course(course1)
course1.enroll_student(student1)
course1.enroll_student(student2)
payment1 = UPIPayment()
payment1.pay(student1.name, course1.course_fees)
course1.record_payment(student1)
payment2 = CardPayment()
payment2.pay(student2.name, course1.course_fees)
course1.record_payment(student2)
course1.display_students()
course1.display_paid_students()
course1.display_pending_students()
university1.display_university()
university1.display_students()
university1.display_faculty()
university1.display_courses()

