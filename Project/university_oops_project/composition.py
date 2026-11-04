# Department objects created inside University
# Strong ownership
# Part lifecycle is tied to whole in the model
class department:
    def __init__(self,department_name):
        self.department_name = department_name
    def display_department(self):
        print("Department name:",self.department_name)
class university:
    def __init__(self,university_name):
        self.university_name = university_name
        self.departments =[
            department("Computer Science"),
            department("Mechanical Engineering")
        ]
    def display_university(self):
        print("University name:", self.university_name)
        for department in self.departments:
            department.display_department()
university1 = university("LNCT")

university1.display_university()