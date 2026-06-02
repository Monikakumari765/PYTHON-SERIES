class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Salary:", self.salary)

# Create Employee Objects
emp1 = Employee(101, "Rahul", 30000)
emp2 = Employee(102, "Priya", 40000)

# Call Methods Using Objects
print("Employee 1 Details:")
emp1.display()

print("\nEmployee 2 Details:")
emp2.display()