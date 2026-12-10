# This first approach below has an issue that is when one of the file is not presnet, the exception is raised from the open part itself and therefore the content of the other files that are there are also not printed.

def process():
    try:
        with(
            open("Advanced Python 1/Practice Set/1.txt") as f1,
            open("Advanced Python 1/Practice Set/2.txt") as f2,
            open("Advanced Python 1/Practice Set/3.txt") as f3
        ):
            print(f"The content of the first file is : {f1.read()}")
            print(f"The content of the second file is : {f2.read()}")
            print(f"The content of the third file is : {f3.read()}")
    except Exception as e:
        print(f"This error occured : {e}")

# In the second approach below, we are using dedicated try-except blocks for every single file and therefore the content is correctly printed for all the available files and for those that are not there, the exception is raised

def process1():
    try:
        with(open("Advanced Python 1/Practice Set/1.txt") as f):
            print(f"The content of the first file is : {f.read()}")
    except Exception as e:
        print(f"This error occured : {e}")

    try:
            with(open("Advanced Python 1/Practice Set/2.txt") as f):
                print(f"The content of the second file is : {f.read()}")
    except Exception as e:
            print(f"This error occured : {e}")

    try:
            with(open("Advanced Python 1/Practice Set/3.txt") as f):
                print(f"The content of the third file is : {f.read()}")
    except Exception as e:
            print(f"This error occured : {e}")
    

if __name__=="__main__":
    print(f"Using a single try-except block for all the three files : ")
    process()
    print("\n")
    print("Using individual try-except blocks for every single file : ")
    process1()