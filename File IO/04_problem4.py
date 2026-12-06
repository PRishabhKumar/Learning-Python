def convert():
    with open("donkey_file.txt") as f:
        content = f.read()
    content = content.replace("donkey", "#####")
    with open("donkey_file.txt", 'w') as f:
        f.write(content)
    print("DONE...")

convert()