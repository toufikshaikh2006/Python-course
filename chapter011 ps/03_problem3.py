class Employee:
    salary = 234
    increment = 20 # percentage   
    #increment = percentage increase in salary

    @property
    def salaryAfterIncrement(self):
        return self.salary * (1 + self.increment / 100)
    
    @salaryAfterIncrement.setter
    def salaryAfterIncrement(self,new_salary): # Calculate increment % from the given new salary
        self.increment = ((new_salary/self.salary) - 1)*100


e = Employee()
# print(e.salaryAfterIncrement)
e.salaryAfterIncrement = 280.8  
print(e.increment) 