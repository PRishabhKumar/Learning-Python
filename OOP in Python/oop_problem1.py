class Programmer:
    def __init__(self, name, age, salary, company="Microsoft"):
        self.name = name
        self.age = age
        self.salary = salary
        self.company = company
    def display_information(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Salary : {self.salary}")
        print(f"Company : {self.company}")

if __name__=="__main__":
    name = input("Enter the name of the Employee : ")
    age = input("Enter the age of the Employee : ")
    salary = input("Enter the salary of the Employee : ")
    company = input("Enter the company that the Employee works in : ")
    worker1 = Programmer(name, age, salary, company)
    worker1.display_information()