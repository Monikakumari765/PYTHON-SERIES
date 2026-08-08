class student:
    def __init__(self,name,age):
       self.name=name
       self.age=age
    def display(self):
        print(f"name:{self.name},age:{self.age}")
s1=student("monika",19)
s1.display()
