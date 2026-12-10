# Exception handling in any programming language is used to prevent the program from crashing when there are any errors or in case any invlid inputs are passed on to the code. In such cases, we want the error/exception should be clearly explained to the user in simple terms without crashing the entire program and also whatever logic is written after the line causing the exception, which might be correct and independent of the exception-causing line, that should run as it is.

# In python we use the try-except block to perform exception handling. The code that might contain and exception-causing line(s) is written inside the try block and the message to be print OR the logic to be executed in case that exception occurs is written in the except block

# Simple example of try-except block

# 1) Without exception handling

# print("WITHOUT EXCEPTION HANDLING...")
# print(f"The number is : {int(input("Enter the number : "))}")
# print("Thank you")

# 2) With exception handling

try:
    print("WITH EXCEPTION HANDLING...")
    print(f"The number is : {int(input("Enter the number : "))}")    
except Exception as e:
    print("Please enter a valid number...")
print("Thank you") # this thank you will still print even when there is an exception and therefore this shows that when we use try-except blocks, then the logic after the exception-causing line(s) that are correct are still executed and the entire program is not abruptly terminated


# =================================================== CATCHING MULTIPLE TYPES OF EXCEPTIONS ===================================================

# We can have multiple different types of exceptions and we can have different logic defined for handling evey single one of them. 

try:
    number = int(input("Enter the number : "))
    print(f"Quotient of the number divided by 0 is : {number/0}")
    print(f"Value of b is  : {b}") # This will raise a general Exception
except ValueError as value:
    print("Please enter a valid number...")
except ZeroDivisionError as zeroError:
    print("Division by 0 is not allowed....")
# this line below is used to catch general exceptions
except Exception as e:
    print("Some random/general exception occured...")


# =================================================== RAISING EXCEPTIONS IN OUR CODE ===================================================

# We can raise exceptions with custom messages/functions in our code wherever we feel that there might be a possiblity of exceptions occuring

try:
    number1 = int(input("Enter the first number : "))
    number2 = int(input("Enter the second number : "))
    if number2 == 0:
        raise ZeroDivisionError("Division by 0 is not allowed in this code...")
    else:
        print(f"Quotient of dividing {number1} by {number2} is : {number1/number2}")
except Exception as e:
    print(f"This error occured : {e}")


# =================================================== TRY-EXCEPT WITH ELSE ===================================================

# In many cases, we need to check if the code in the try block is successful and in case of an error, the logic written in the except block gets executed but in many cases, we also have some logic that is to be executed if the code in the try block runs correctly. This code can be written in the else block that is specified after the except block

print("DEMO OF TRY-CATCH WITH ELSE")

try:
    number1 = int(input("Enter the number : "))
    print(f"The number is : {number1}")
except Exception as e:
    print(f"This error occured : {e}")
else:
    print("Try block ran correctly.....")

# =================================================== TRY-EXCEPT WITH FINALLY ===================================================

# Again, in many cases, there is come code that has to be run regardless of whethe the try block was successful or not. All that code is written in the 'finally' block that is also specified after the except block

print("DEMO OF TRY-CATCH WITH FINALLY")

try:
    number = int(input("Enter the number : "))
    print(f"The number is : {number}")
except Exception as e:
    print(F"This error occured : {e}")
finally:
    print("THIS IS THE 'finally' BLOCK RUNNING")





