# Objects interact with each other
# Independent objects
# General relationship
from student import student 
class course:
    def __init__(self,course_name):
        self.course_name  = course_name 
    def display_course(self):
        print("Course name :" , self.course_name)
    def enroll_student(self,student):
        print(student.name, "enrolled in", self.course_name)

student1 = student("Adi", 26, 101, "Data Science")

course1 = course("Python Programming")
course1.display_course()
course1.enroll_student(student1)
