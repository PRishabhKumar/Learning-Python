with open("log.txt") as f:
    content1 = f.read()

with open("file_copy.txt") as f:
    content2 = f.read()

if content1==content2:
    print("YES, CONTENT OF BOTH FILES ARE THE SAME...")
else:
    print("NO, CONTENT OF BOTH THE FILES ARE NOT THE SAME......")