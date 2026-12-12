class employee: # Class Employee
    sal = 4000
    def get_salary(self):
        self.sal = 3000
        print(self) # It is referencing to the object 
        return 50000
g = employee() # Object g of class Employee
print(g.get_salary()) # Here self = g

e = employee()
print(e.get_salary()) # Here self = e
print(e.sal)