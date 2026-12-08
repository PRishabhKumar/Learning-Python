class Employee:
    def __init__(self, name, age, dept, salary, increment):
        self.name = name
        self.age = age
        self.dept = dept
        self.salary = salary
        self.increment = increment
    def disp(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Department : {self.dept}")
        print(f"Salary : {self.salary}")
        print(f"Increment : {self.increment}")
    # property decorator to use salaryAfterIncrement
    @property
    def salaryAfterIncrement(self):
        return self.salary*(1+(self.increment/100))
    # adding the setter
    @salaryAfterIncrement.setter
    def salaryAfterIncrement(self, salary):
        # here we are calculating the increment from the formula new_salary = old_saalry*(1+increment/100)
        self.increment = ((salary/self.salary) - 1)*100

if __name__=="__main__":
    name = input("Enter the name : ")
    age = int(input("Enter the age : "))
    dept = input("Enter the department : ")
    salary = int(input("Enter the salary : "))
    increment = int(input("Enter the increment : "))
    e1 = Employee(name, age, dept, salary, increment)
    print(f"Here are all the employee details : ")
    e1.disp()
    # now here we are using the property decorator to set the salaryAfterIncrement as a simple attribute although it is a function
    e1.salaryAfterIncrement = 2100000
    # now we use the setter to see that based on this new salary after increment, what was the increment that was used to get this new salary
    print(f"The increment used to get this new updated salary after increment of Rs {e1.salaryAfterIncrement} is : {e1.increment}")
    
