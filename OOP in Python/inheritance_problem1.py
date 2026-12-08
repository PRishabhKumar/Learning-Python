class vector_2d:
    def __init__(self, i, j):
        self.i = i
        self.j = j
    def disp(self):
        print(f"The vector is : {self.i}i, {self.j}j,", end=" ")

class vector_3d(vector_2d):
    def __init__(self, i, j, k):
        super().__init__(i, j)
        self.k = k
    def disp(self):
        super().disp()
        print(f"{self.k}k")

if __name__=="__main__":
    i = int(input("Enter the valus for i : "))
    j = int(input("Enter the valus for j : "))
    k = int(input("Enter the valus for k : "))
    v1 = vector_3d(i, j, k)
    print("Here is the vector information : ")
    v1.disp()