class Employee:
    language = "python"  # This is a class attribute 
    salary = 1200000

    def __init__(self, name:str, salary:int, language:str): #dunder method which is automatically called
        self.name = name
        self.salary = salary
        self.language = language
        print("I am creating an object") 

    def getInfo(self):
        print(f"The language is {self.language}. The salary is {self.salary}")

  
    def greet(self):
        print("Good morning")



akbar = Employee("Akbar",1300000,"Javascript")
print(akbar.name,akbar.salary,akbar.language)