with open("log.txt") as f:
    lines = f.readlines()

for line in lines:
    if "python" in line.lower():
        print("YES, python is present in this log file...")
        break
else:
    print("NO, python is not present is not present in this log file..")