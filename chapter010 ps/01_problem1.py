class Programmer:
    company = "Microsoft"
    def __init__(self, name:str, salary:int, pin:int):
        self.name = name
        self.salary = salary
        self.pin = pin


p = Programmer("Sam", 1200000, 4151109)
print(p.name, p.salary, p.company)
r = Programmer("Rahul", 1200000, 4151109)
print(r.name, r.salary, r.company)