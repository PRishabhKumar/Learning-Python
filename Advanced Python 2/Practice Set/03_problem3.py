table = [7, 14, 21, 28, 35, 42, 49, 56, 63, 70]
string = "\n".join(map(str, table)) # join() works only on strings and if the list has integers then we need to explicitly convert it into strings before doing the join

print(string)