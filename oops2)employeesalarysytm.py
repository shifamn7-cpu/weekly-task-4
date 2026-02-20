#2)EMPLOYEE SALARY SYSTEM
class Employee:
    def __init__(self,name,employee_id,salary):
        self.name=name
        self.employee_id=employee_id
        self.salary=salary
    def increase_salary(self,amount):
        if amount>0:
            self.salary+=amount
            print(f"Salary increased by {amount}")
        else:
            print("enter a positive amount.")
    def display_salary(self):
        print("~~Employee Details~~")
        print("Employee Name:",self.name)
        print("Employee ID:",self.employee_id)
        print("Salary:",self.salary)
p1=Employee("rifa",1002,37000)
p1.increase_salary(3900)
p1.display_salary()    
    