class vector:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z
    def __add__(self, v2):
        return vector(self.x + v2.x, self.y+v2.y, self.z+v2.z)
    def __mul__(self, v2):
        return vector(self.x*v2.x, self.y*v2.y, self.z*v2.z)
    def __str__(self):
        return f"{self.x}i + {self.y}j + {self.z}k"
    # overriding the __len__() function
    def __len__(self):
        return 3 # we are hardcoding the values here because we have fixed it to be a 3 dimensional vector but if the length were to be variabled, then we would have to take input and use lists instead of three distinct x, y, z variables and in that case, we can simply return the length of the list from the overloaded __len__() function to get the lnegth of the vector

if __name__=="__main__":
    a, b, c = map(int, input("Enter the x, y, z, values for the first vector : ").split())
    v1 = vector(a, b, c)
    a, b, c = map(int, input("Enter the x, y, z, values for the first vector : ").split())
    v2 = vector(a, b, c)
    print("Sum : ")
    print(v1+v2)
    print("Product : ")
    print(v1*v2)    
    print(f"The length of the vector is : {len(v1)}")
    
