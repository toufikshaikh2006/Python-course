class Employee:
    def __init__(self):
        print("Constructor on Manager")
    a = 1

class Programmer(Employee):
    def __init__(self):
        print("Constructor on Manager")
    b = 2

class Manager(Programmer):
    def __init__(self):
        super().__init__()
        print("Constructor on Manager")
    c = 3

# o = Employee()
# print(o.a) # prints the a  attribute
# # print(o.b) Shows an error is no b attribute in Employee class

# o = Programmer()
# print(o.a,o.b)

o = Manager()
print(o.a, o.b, o.c)