# now we can simply define a variable in python like a = 5
# here we know that a is an integer and therefore we might also want to use all the integer functions to be applied on this variable but that is not possible in this case as python is just storing the value in memory against the name of 'a' but it is not storing what is the type of data that is stored in that variable. Also, we can also change the value of 'a' to a completely different type in the very next line like a = "P Rishabh Kumar". Therefore we can also have type definitions that let us assign a specific data type to a variable so that all functions related to that data type can be used with that variable.

n : int = 7
# now we can access all the methods of integers on this variable
print(f"Number of set bits in the binary representation of the number is : {n.bit_count()}") # this function, for example returns the number of set bits i.e. number of 1's in the binary representation of the number
print(f"Integer : {n}")
string : str = "P Rishabh Kumar"
print(f"String : {string}")


# defining type delcarations in functions return type and its parameters

def add(number1:int, number2:int)->int:
    return number1+number2

print(f"Sum of both the entered numbers is : {add(int(input("Enter the first number : ")), int(input("Enter the second number : ")))}")


# ================================================== ADVANCED TYPE HINTS (typing module) ==================================================
 # There are some advanced type hints that we can get from the 'typing' module. Using these, we can assign coplex types likes lists, tuples, dictionaries etc to variables just like the primitive types like int and str

from typing import List, Tuple, Dict

list1 : List[int] = [1, 2, 3, 4, 5] ## this is a list of integers
tuple1 : Tuple[int] = (1, 2, 3, 4, 5) # this is a tuple of integer
dict1 : Dict[int, int] = {1:1, 2:2, 3:3, 4:4, 5:5} ## this is a dictionary where both the keys as well as the values are integers
print(f"List is : {list1}\nTuple is {tuple1}\n Dictionary is {dict1}")