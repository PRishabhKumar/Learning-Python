with open("log.txt") as f:
    content = f.read()
with open("log.txt", 'w') as f:
    content = ""
    f.write(content)

print('DONE')