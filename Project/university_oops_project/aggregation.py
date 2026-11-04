# One object contains references to other objects
#Whole–part relationship
#Independent lifecycles
from student import student
class university:
    def __init__(self,university_name,students):
        self.university_name = university_name
        self.students = students
    def display_students(self):
        print("University name:",self.university_name)
        for student in self.students:
            student.display_student()
student1 = student("Adi", 26, 101, "Data Science")
student2 = student("Rahul", 23, 102, "Python")

university1 = university("LNCT", [student1, student2])

university1.display_students()
