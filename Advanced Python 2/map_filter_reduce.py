from functools import reduce

# These are methods that let us create new iterables from existing iterables by modiyfing the values by performing any operations etc

# 1) map() --> this applies a specified function to all the elements in a list and create a new iterable list out of it. The syntax is map(function, list)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

square = lambda number : number**2

squares = map(square, numbers) # this returns an iterable map object and not a list so before printing it or using it for any other operation, we have to first explicitly convert it into a list
print(f"Squares are : {list(squares)}")

# 2) filter() --> This function is used select certain elements from a list based on some conditions. The syntax is filter(function, list)

even_numbers = list(filter(lambda number : number%2==0, numbers))
print(f"The list of even numbers is : {even_numbers}")


# 3) reduce() --> This function is used to convert an iterable into a single value by performing a certain operation on it. Syntax is value = reduce(function, list)

sum = lambda number1, number2 : number1+number2 # this is the function to sum two numbers

total = reduce(sum, numbers) # IMPORTANT --> reduce is not a built in function and it has to be imported from the functools module

print(f"The sum of all the numbers in the list is : {total}")


