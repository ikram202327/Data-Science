class Employee:
    def __init__(self,salary,name,bond):
        self.salary = salary
        self.name = name
        self.bond = bond
    def get_salary(self):
        return self.salary
    def get_info(self):
        print(f"The name of the employee is {self.name}. Salary is {self.salary}.\nThe bond is {self.bond} years.")

e = Employee(56000,'kl',3)
print(e.get_salary())
print(e.get_info())
print(dir(e))