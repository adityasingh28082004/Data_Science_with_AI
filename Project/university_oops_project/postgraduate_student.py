from student import student 
class postgraduate_student(student):
    def __init__(self, name,age, student_id,course,reasearch_topic):
        super().__init__(name,age,student_id,course )
        self.reasearch_topic = reasearch_topic
    def display_info(self):
        super().display_info()
        print("Research Topic:",self.reasearch_topic)
if __name__ == "__main__":

    pg_student = postgraduate_student(
        "Amit", 24, 301, "MSc Data Science", "Artificial Intelligence"
    )

    pg_student.display_info()