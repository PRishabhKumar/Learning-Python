numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

divisible_by_5 = list(filter(lambda number : number%5==0, numbers))

print(f"Numbers divisible by 5 are : {divisible_by_5}")