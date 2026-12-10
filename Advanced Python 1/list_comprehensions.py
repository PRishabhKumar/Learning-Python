# This is basically a vey elegant way to create lists in python. It basically allows us to create a new list from the elements of another list either based on some conditions or by performing some operations on it.

list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 # Lets say we want to create another list that contains only the even numbers from list1
 # The traditional and long way to do that is : 
# Old way : 

list2 = []
for number in list1:
    if number%2==0:
        list2.append(number)

print(f"List 2 is : {list2}")

# However we can use list comprehensions to do the same thing in a single line

# Using list comprehensions

list2 = [number for number in list1 if number%2==0]
print(f"List 2 is : {list2}")

# We an also take the elements of one list, perform some operations, on it and then make a new list out of the results of those operations

names = ["Al", "Christopher", "Mia", "Alexander", "Jo", "Elizabeth", "Raj", "Maximilian", "Eve", "Sebastian"]

for (i, name) in enumerate(names):
    print(f"{name} --> {len(name)}")

new_names = [name+" Kumar" for name in names]
print(f"After adding Kumar, the new names are :")
for name in new_names:
    print(name)
print("\n")
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"Number is : {numbers}")
sq = [number*number for number in numbers]
print("\n")
print(f"Squares are : {sq}")
cu = [number**3 for number in numbers]
print("\n")
print(f"Cubes are : {cu}")