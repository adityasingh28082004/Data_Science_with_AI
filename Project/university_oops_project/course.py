from student import student
class Course:
    def __init__(self, course_name, course_fees):
        self.course_name = course_name
        self.course_fees = course_fees
        self.students = []
        self.paid_students = []
    def display_course(self):
        print("Course Name:", self.course_name)
        print("Course Fees:", self.course_fees)
    def enroll_student(self, student):
        self.students.append(student)
        print(student.name, "enrolled in", self.course_name)
    def record_payment(self, student):
        self.paid_students.append(student)
        print(student.name, "payment recorded successfully")
    def display_students(self):
        print("Enrolled Students:")
        for student in self.students:
           print(student.name)
    def display_paid_students(self):
        print("Students who paid the fees:")
        for student in self.paid_students:
            print(student.name)
    def display_pending_students(self):
        print("Students with pending fees:")
        for student in self.students:
          if student not in self.paid_students:
            print(student.name)
    
 

if __name__ == "__main__":
    course1 = Course("Python Programming", 25000)
    
    student1 = student("Aditya", 26, 101, "Data Science")
  
    
    student2 = student("Rahul", 23, 102, "Python")
    course1.enroll_student(student1)
    course1.enroll_student(student2)
    course1.display_students()
   