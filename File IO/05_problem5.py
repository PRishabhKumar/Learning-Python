words = ["donkey", "village", "farmer", "basket", "apples", "cheerful"]

with open("donkey_file.txt") as f:
    content = f.read()

for word in words:
    content = content.replace(word, "#"*len(word))

with open("donkey_file.txt", 'w') as f:
    f.write(content)

print("DONE")