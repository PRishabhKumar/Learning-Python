class calc:
    def __init__(self, number):
        self.number = number
    # finding square
    def square(self):
        return self.number*self.number
    # finding cube
    def cube(self):
        return self.number*self.number*self.number
    # finding square root
    def sqrt(self):
        return self.number**(1/2)

if __name__=="__main__":
    number = int(input("Enter the number : "))
    c1 = calc(number)
    print(f"Square : {c1.square()}")
    print(f"Cube : {c1.cube()}")
    print(f"Square Root : {c1.sqrt()}")

    