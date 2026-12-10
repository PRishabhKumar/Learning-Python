# Here, we have to write a program that finds the max value in a list using the reduce() function

from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

max_number = reduce(lambda number1, number2 : max(number1, number2), numbers)

print(f"The max value in this list is : {max_number}")