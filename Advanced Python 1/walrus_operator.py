## this is a recently added feature in python that lets us assign values to variables as a part of expressions
# just like how we had operators like +=, -= *=, /= etc in other programming languages where the value gets computed using the old value of the varaible and the new computed value gets assigned to the same variable again. This is officially called as "assignment expresion"
# For example : a = 1
#               a+=3 --> this is the same as writing a = a+3

# now python lets you do this using the walrus operator i.e. :=

# normal approach

list1 = [1, 2, 3, 4, 5, 6]
n = len(list1)
if n>5:
    print(f"List length ({n}) is too long...")
else:
    print(f"List length({n}) is under the limits..")

# new approach using walrus operator

list2 = [1, 2, 3, 4, 5]

if (n:=len(list2))>5:
    print(f"The length of this list ({n}) is too long....")
else:
    print(f"The length of the list ({n}) is under the limits....")

 # IMPORTANT : Here, we have written n:=len(list2)>5 and here first the length is calculated, followed by the comparison i.e. len(list2)>5 is first executed and the results of that comparison is stored in the 'n' and therefore in this case, we will get the output as "The length of the list (true) is too long" OR "The length of this list (false) is under the limits"

 # if we still want to access the length and not the result of the comparison, then in that case, we can simply put '()' around the assignment so first the assignment n = len(list2) will execute and then the comparison n>5 will execute and therefore in this case, we will get the actual length value instead of just getting true or false