class random_class:
    a = 26
    def __init__(self, a):
        self.a = a
    def disp(self):
        print(f"The number is : {self.a}")
    @staticmethod
    def greet():
        print("Hello, how are you ??")

if __name__=="__main__":
    number = int(input("Enter the number : "))
    rc1 = random_class(number)
    print("Before explicit variable modifiation : ")
    rc1.disp()
    rc1.a = 1000
    print("After explicit variable modification : ")
    rc1.disp()
    print(f"Value of the orignal class variable : {random_class.a}")
    print("Greeting : ")
    rc1.greet()