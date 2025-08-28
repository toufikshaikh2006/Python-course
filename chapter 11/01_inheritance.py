class Employee:
    company = "ITC"
    name = "Default"
    salary = 12000000
    language = "Python"
    def show(self):
        print(f"The name of the Employee is {self.name} and the salary is {self.salary}")

# class Programmer:
#     company = "ITC Infotech"
#     def show(self):
#         print(f"The name is {self.name} and the salary is {self.salary}")

#     def showLanguage(self):
#         print(f"The name is {self.name} and be is good with {self.Language} language")

class Programmer(Employee):
    company = "ITC Infotech"
    def showlanguage(self):
        print(f"The name is {self.name} and be is good with {self.language} language")

a = Employee()
b = Programmer()

print(a.company,b.company)