class Animals:
    def __init__(self, age, color):
        self.age = age
        self.color = color
    def sleep(self):
        print(f"I am sleeping...")
    def eat(self):
        print(f"I am eating....")

# create pets class from Animals

class pet(Animals):
    def __init__(self, name, age, color):
        super().__init__(age, color)
        self.name = name

# create the dog class

class dog(pet):
    def __init__(self, name, age, color, breed):
        super().__init__(name, age, color)
        self.breed = breed
    @staticmethod
    def play():
        print("I am Playing")
    def bark(self):
        print(f"{self.name} is barking....")

if __name__=="__main__":
    name = input("Enter the name of the dog : ")
    age = int(input("Enter the age of the dog : "))
    color = input("Enter the color of the dog : ")
    breed = input("Enter the breed of the dog : ")
    d1 = dog(name, age, color, breed)
    d1.eat()
    d1.play()
    d1.bark()
    d1.sleep()