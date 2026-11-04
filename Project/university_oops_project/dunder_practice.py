from student import student
from person import person
class Course:
    def __init__(self, course_name, students):
        self.course_name = course_name
        self.students = students

    def __len__(self):
        return len(self.students)
class Fees:
    def __init__(self, tuition_fee, library_fee):
        self.tuition_fee = tuition_fee
        self.library_fee = library_fee

    def __add__(self, other):
        total = self.tuition_fee + self.library_fee
        total += other.tuition_fee + other.library_fee
        return total

course1 = Course("Python", ["Adi", "Rahul", "Amit"])

print(len(course1))
fees1 = Fees(50000, 5000)
fees2 = Fees(30000, 2000)

print(fees1 + fees2)
student1 = student("Adi", 26, 101, "Data Science")
# isinstance() in Python :
# isinstance() is a built-in Python function used to check whether an object
# belongs to a particular class or its subclass.
print(isinstance(student1, student))
print(isinstance(student1, object))
print(isinstance(student1, str))
print(isinstance(student1, person))
print(isinstance(student1, student))