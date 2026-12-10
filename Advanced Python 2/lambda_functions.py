# Lambda functions are functions that are created using an expression and the 'lambda' keyword

# Traditional way of creating a function to calculate the square of a number

def square(number):
    return number*number

# Creating a function to find the square using lamda functions

square1 = lambda number: number*number


if __name__=="__main__":
    print(square(int(input("Enter the number : "))))
    print(square1(int(input("Enter the second number : "))))
