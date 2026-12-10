# This is a very popular coding convention in python that whenever we are done wriitng all the code/functions or classes and now we are starting the main part of the program from where the control will enter the program,then we start that block with : 
# if __name__=="__main__":
#      <main program entry point>

# Here, the __name__ evalutes to the name of the module from where that code is being executed. If the code is being run through the command line, then this __name__ evaluates to "___main__" and therefore the comparison with that string


def add(number1, number2):
    return number1+number2

if __name__ == "__main__":
    print(f"__name__ is {__name__}")
    print(f"Sum is : {add(int(input("Enter the first number : ")), int(input("Enter the second number : ")))}")

# if a python file is being imported in another file as a module, then its __name__ will print the name of the file where it is imported

print("\n")
print("\n")
print("\n")

print("When the imported file is in the same folder as the file that is importing it : ")

import exporter 

print(__name__) # this will print __main__ because it is being run from the command line but for the expoerted, we will get __name__ of the exported is exporter


print("\n")
print("\n")
print("\n")

print(f"When the imported file is in a different folder than the file that is importing it : ")

print("\n")
print("\n")

# in this the entire path like folder.subfolder1.subfolder2.....subfoldern.file_name will be printed

from exports import exporter2 # this wil print exports.exporter2
