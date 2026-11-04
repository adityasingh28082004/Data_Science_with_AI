from student import student
from faculty import faculty
from course import Course
class University:
    def __init__(self, university_name):
        self.university_name = university_name
        self.students = []
        self.faculty_members = []
        self.courses = []
    def add_student(self, student):
        self.students.append(student)
        print(student.name, "added to", self.university_name)
    def add_faculty(self, faculty):
        self.faculty_members.append(faculty)
        print(faculty.name, "added to", self.university_name)
    def add_course(self, course):
        self.courses.append(course)
        print(course.course_name, "added to", self.university_name)
    def display_university(self):
        print("University Name:", self.university_name)
    def display_students(self):
        print("Students in", self.university_name)
        for student in self.students:
          student.display_info()
    def display_faculty(self):
        print("Faculty Members in", self.university_name)
        for faculty in self.faculty_members:
         faculty.display_info()
    def display_courses(self):
        print("Courses offered by", self.university_name)
        for course in self.courses:
         course.display_course()
if __name__ == "__main__":
    university1 = University("LNCT")

    student1 = student("Aditya", 26, 101, "Data Science")

    university1.add_student(student1)

    university1.display_university()
    university1.display_students()
    faculty1 = faculty("Rahul", 23, 201, "Python")

    university1.add_faculty(faculty1)

    university1.display_faculty()
    course1 = Course("Python Programming", 25000)

    university1.add_course(course1)

    university1.display_courses()
