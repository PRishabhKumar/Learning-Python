# We now have | and |= operators that allow merging of tow or more dictionaries. '|' merges dictionaries and stores into another variable but '|=' does the merging and stores it in one of the dictionaries 

# if in the dictionaries to be merged have same keys, then the value for that key that comes latest dictionary is considered. For example, if we have {'a' : 1, 'b' : 2, 'c' : 3} and {''c : 4, 'd' : 4, 'e' : 5}, then d1|d2 will have 'c' : 4 and not 'c' : 3 and it also cannot have both as well because keys should be unique in a dictionary

d1 = {
    'A': 1,
    'B': 2,
    'C': 3
}

d2 = {
    'D': 4,
    'E': 5,
    'F': 6
}

d3 = {
    'G': 7,
    'H': 8,
    'I': 9
}

d4 = {
    'J': 10,
    'K': 11,
    'L': 12
}

merged = d1|d2
d3|=d4

print(f"Merged Dictionary using '|': {merged}")
print(f"Merged Dictionaries using '|=' : {d3}")