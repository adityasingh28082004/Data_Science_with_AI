class person ():
    def __init__ (self , name , age ):
        self.name = name 
        self.age = age 
    def display_info(self):
        print("Name :", self.name)
        print("Age :",self.age)
    def __str__(self):
      return f"Person(name={self.name}, age={self.age})"
    def __repr__(self):
     return f"person('{self.name}', {self.age})"
if __name__ == "__main__":
 person1= person('adi',26)
 person1.display_info()
 print(person1)
 print(repr(person1))
