## match case is python's version of the switch case in other languages like C, C++ and Java.
# lets you execute different logic based on the different values of a certain variable without writing multiple and nested if-else-if ladders

# the syntax is 
#  match <name of variable whose value is to be compared>:
#       case <value1>:
#           logic
#       case <value2>:
#           logic
#       .
#       .
#       .
#       .
#       case <value_n>:
#           logic
#       case _: --> This is the alias for the default case in other languages
#           default_logic     

def get_status_code_meaning(code):
    match code:
        case 200:
            return "OK"
        case 201 :
            return "OK created"
        case 403:
            return "Forbidden"
        case 404:
            return "Not Found"
        case 500:
            return "Internal Server Error"
        case _:
            return "Not a valid HTTP Status Code"

code = int(input("Enter the HTTP Status Code to get its meaning : "))
print(f"Meaning : {get_status_code_meaning(code)}")
