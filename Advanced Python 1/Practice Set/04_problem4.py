def divide(number1, number2):
    try:
        if number2==0:
            raise ZeroDivisionError("Inifite")
        else:
            print(f"{number1}/{number2} = {number1/number2}")
    except ZeroDivisionError as e:
        print(e)

if __name__=="__main__":
    divide(int(input("Enter the first number : ")), int(input("Enter the second number : ")))