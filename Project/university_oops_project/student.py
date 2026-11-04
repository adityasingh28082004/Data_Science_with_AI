from person import person
from custom_exception import InvalidMarksError 
class student(person):
    university = "barkatullah university"
    university_address= "bhopal"
    @classmethod
    def change_university(cls,new_university):
        cls.university = new_university
    @staticmethod
    def is_valid_age(age):
        return age >= 18
    def calculate_fees(self,tution_fees,library_fees=0):
       total_fees = tution_fees + library_fees
       print("Total fees:", total_fees)
    def calculate_total_fees(self,*fees):
        total = sum(fees)
        print("Total fees:",total)


    def __init__(self,name,age,student_id,course):
        super().__init__(name,age)
        self.student_id = student_id
        self.course = course
        self.__marks = 85
    def display_student(self):
        super().display_info() 
        print("Student_id:",self.student_id)
        print("Course:",self.course)
    def  display_info(self):
        super().display_info()
        print("Student_id:",self.student_id)
        print("Course:",self.course)
    def get_marks(self):
       return self.__marks
    def set_marks(self,marks):
       if 0 <= marks <= 100:
           self.__marks = marks
           print("Marks updated successfully")
       else:
            raise InvalidMarksError("Marks must be between 0 and 100")
    @property
    def marks(self):
        return self.__marks
    @marks.setter
    def marks(self,marks):
        if 0 <= marks <= 100:
            self.__marks = marks
            print("Marks updated successfully")
        else:
            raise InvalidMarksError("Marks must be between 0 and 100")
   



       
if __name__ == "__main__":
 
  student1 = student("Adi", 26, 101, "Data Science")
  student2 = student("Rahul", 23, 102, "Python")
  student1.calculate_fees(50000)
  student1.calculate_fees(50000,5000)
  student1.calculate_total_fees(50000,5000)
  student1.calculate_total_fees(50000,5000,2000)
  student1.change_university("LNCT")
  print(student1.is_valid_age(20))
  print(student2.is_valid_age(15))

 
 
  print("student1 :", student1.name)
  print(student1.university)
  print("student2:", student2.name)
  print(student2.university)
  print("Marks:", student1.marks)
  student1.marks = 95

  print("Updated Marks:", student1.marks)
  try:
    student1.marks = -50

  except InvalidMarksError as e:
    print("Error:", e)
  try:
    student1.set_marks(150)

  except InvalidMarksError as e:
    print("Error:", e)


