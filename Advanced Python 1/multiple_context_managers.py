# Multiple context managers allow you to open multiple files together in a single with() statement and process them together

with(
    open("file1.txt") as f1,
    open("file2.txt") as f2
):
    print(f"Content of the first file : {f1.read()}")
    print(f"Content of the second file : {f2.read()}")

