# Define a class
class Student:
    """A simple Student class"""
    
   
    # Constructor method (__init__)
    def __init__(self, name, age, grade):
        self.name = name    # Instance variable
        self.age = age      # Instance variable
        self.grade = grade  # Instance variable
    

    # Method (function inside class)
    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Grade: {self.grade}")