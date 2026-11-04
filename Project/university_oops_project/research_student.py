# Example of multiple inheritance
from person import person 
from research import Research
# MRO stand for method resolution order. 
class ResearchStudent(person,Research):
    def __init__(self,name,age,research_area,guide_name):
        person.__init__(self,name,age)
        Research.__init__(self,research_area,guide_name)
    def display_info(self):
        super().display_info()
        self.display_research()

if __name__ == "__main__":

    student1 = ResearchStudent(
        "Aditya", 24, "Artificial Intelligence", "Dr. Sharma"
    )

    student1.display_info()
    print(ResearchStudent.mro())
