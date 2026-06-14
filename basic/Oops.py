'''
basic idea for function

class Employee:
    salary = 89
    def getSalary(self):
        return self.salary
    
rohan = Employee()
print(rohan.salary)

'''
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def getSalary(self):
        return self.salary
    
rohan = Employee("rohan", "83764")
print(rohan.name)
print(rohan.salary)

Rytnix = Employee("Rytnix", "8379964")
print(Rytnix.name)
print(Rytnix.salary)
