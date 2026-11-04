from person import person
class faculty(person):
    def __init__(self,name,age,faculty_id,subject):
        super().__init__(name,age)
        self.faculty_id = faculty_id
        self.subject = subject
    
    def display_info(self):
        super().display_info()
        print("Faculty_id:",self.faculty_id)
        print("Subject:",self.subject)
if __name__ == "__main__":
 faculty1 = faculty('Rahul',23,201,'Python')
 faculty1.display_info()