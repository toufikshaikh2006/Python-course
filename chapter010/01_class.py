class Employee:
    name = "akbar"
    language = "py" # This is a class attribute 
    salary = 1200000

akbar = Employee()
akbar.name = "Akbar" # This is a instance attribute 
print(akbar.name, akbar.language, akbar.salary)


rohan = Employee()
rohan.name = "Rohan" 
print(rohan.name, rohan.language, rohan.salary)

#  Here name is instance attribute and salary and
# language Attribute as they directly belong to the class

