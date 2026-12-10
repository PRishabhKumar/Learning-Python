# If we declare a variable as global, then we can modify its value, even outside of its scope

# WITHOUT HAVING GLOBAL VARIABLES

def add(number1):
    number2 = 10
    return number1+number2


number2 = 20 # Here even though we are assigning a differnet value to number2, but still when the function runs, it still adds 10 to the entered number and not 20. This is because the 'number2' defined inside the function has its scope limited to only that function block and therefore if we are writing a differnet value for that variable outside of its scope, then it will creat a new variable with the same name, the new value and a new scope based on where it is being defined 

# But if we want to change the value of that variable that is defined inside the function, outside of its scope, then we need to mark it as 'global'

# WITH GLOBAL VARIABLES

number2 = 10

def add1(number1, number):
    global number2
    number2 = number # this will chane the value of the number2 that is defined above
    return number1+number2

if __name__=="__main__":
    print(f"The entered number, after adding 10 to it is : {add(int(input("Enter the number you want to add 10 to : ")))}")
    print("After adding the global variable : ")
    print(f"The sum calculated from the function using global variables is : {add1(int(input("Enter the number (global variable version) : ")), int(input("Enter the second number that you want to add to the first number : ")))}")