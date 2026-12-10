# 1) join() function --> This lets you concatenate the elements of a list or any other iterable into a single string

names = ["Aarav Mehta", "Sophia Bennett", "Kabir Sharma", "Olivia Carter", "Ethan Brooks", "Ananya Iyer", "Daniel Foster", "Zara Khan", "Ryan Mitchell", "Isabella Clarke"]

string = ' '.join(names)

print(f"The concatenated string is : {string}")


# format() function --> Lets you use placeholders in place of actual variables/values

name = input("Enter your name : ")
age = int(input("Enter your age : "))
college = input("Enter your college name : ")

string = "My name is {} and I am {} years old. I study B.Tech CSE in {}".format(name, age, college)

print(string)