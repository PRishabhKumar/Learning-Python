with open("log.txt") as f:
    lines = f.readlines()

line_number = 1
for line in lines:
    if "python" in line.lower():
        print(F"PYTHON FOUND IN LINE NUMBER : {line_number}")
    line_number+=1
print("DONE")