def generate_table(number):
    try:
        table = [number*i for i in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]
        print("The table is : ")
        for a in table:
            print(a)
    except Exception as e:
        print(f"This error occured : {e}")

if __name__=="__main__":
    generate_table(int(input("Enter the number whose table you want : ")))
