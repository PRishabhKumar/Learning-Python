def generate_table(number):
    table = [number*i for i in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]
    with(open("Advanced Python 1/Practice Set/Tables.txt", 'w')) as f:
        for i, value in enumerate(table):
            string = f"{number} x {i} = {value}\n"
            f.write(string)
    print("Table has been saved successfully...")

if __name__ == "__main__":
    generate_table(int(input("Enter the number whose table you want : ")))