#OOPS:
class Employee:
    def set_data(self,name,salary):
        self.name=name
        self.salary=salary
    def show(self):
        print(self.name,self.salary)
         
#  self points to current instances (object ) of classs 

#object creation:
e1=Employee()
e2=Employee()

e1.set_data("monika",10000)
e2.set_data("jasika",20000)
e1.show()
e2.show()

