class Employee:
    language = "python"  # This is a class attribute 
    salary = 1200000

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

  
    def greet(self):
        print("Good morning")



akbar = Employee()
#akbar.language = "javascript"  # This is an instance attribute 
akbar.greet()
#akbar.getInfo()
Employee.getInfo(akbar)

