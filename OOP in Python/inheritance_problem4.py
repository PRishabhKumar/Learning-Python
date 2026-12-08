class Complex:
    def __init__(self, r, i):
        self.r = r
        self.i = i
    def disp(self):
        print(f"The complex number is : {self.r} + {self.i}i")
    # operator overloading
    # here __add__ is the dunder function that is to be used always when we are to overload the '+' operator
    def __add__(self, c2):
        return Complex(self.r+c2.r, self.i+c2.i)
    def __mul__(self, c2):
        return Complex(self.r*c2.r, self.i*c2.i)
    def __str__(self):
        return(f"{self.r} + {self.i}i")
    

if __name__=="__main__":
    r1 = int(input("Enter the first real part : "))
    i1 = int(input("Enter the first imaginary part : "))
    r2 = int(input("Enter the second real part : "))
    i2 = int(input("Enter the second imaginary part : "))
    c1 = Complex(r1, i1)
    c2 = Complex(r2, i2)
    sum = c1+c2
    product = c1*c2
    print(sum)
    print(product)

    # if we just did print(sum), we get the output that looks like --> <__main__.Complex object at 0x0000019E71ED4CD0> and hence we can use another dunder method i.e __str__ to convert the ouptut to a string format. Here, the __str__ dunder function is invoken whenever we use the print() function


    # ============================================== LIST OF DUDNER FUNCTIONS TO BE USED FOR OPERATOR OVERLOADING ==============================================

    # ==========================================
    # ARITHMETIC OPERATORS
    # ==========================================
    #   Add (+)                       __add__(self, other)
    #   Subtract (-)                  __sub__(self, other)
    #   Multiply (*)                  __mul__(self, other)
    #   Division (/)                  __truediv__(self, other)
    #   Floor Division (//)           __floordiv__(self, other)
    #   Modulus (%)                   __mod__(self, other)
    #   Exponentiation (**)           __pow__(self, other)
    #   Matrix Multiplication (@)     __matmul__(self, other)


    # ==========================================
    # COMPARISON OPERATORS
    # ==========================================
    #   Equal To (==)                 __eq__(self, other)
    #   Not Equal To (!=)             __ne__(self, other)
    #   Less Than (<)                 __lt__(self, other)
    #   Greater Than (>)              __gt__(self, other)
    #   Less Than or Equal To (<=)    __le__(self, other)
    #   Greater Than or Equal To (>=) __ge__(self, other)


    # ==========================================
    # AUGMENTED ASSIGNMENT OPERATORS
    # ==========================================
    #   Add and Assign (+=)           __iadd__(self, other)
    #   Subtract and Assign (-=)      __isub__(self, other)
    #   Multiply and Assign (*=)      __imul__(self, other)
    #   Divide and Assign (/=)        __itruediv__(self, other)
    #   Floor Divide and Assign (//=) __ifloordiv__(self, other)
    #   Modulus and Assign (%=)       __imod__(self, other)
    #   Power and Assign (**=)        __ipow__(self, other)
    #   Matrix Multiply and Assign (@=) __imatmul__(self, other)


    # ==========================================
    # UNARY OPERATORS
    # ==========================================
    #   Unary Plus (+obj)             __pos__(self)
    #   Unary Minus (-obj)            __neg__(self)
    #   Bitwise Inversion (~obj)      __invert__(self)
    #   Absolute Value (abs(obj))     __abs__(self)


    # ==========================================
    # BITWISE OPERATORS
    # ==========================================
    #   Bitwise AND (&)               __and__(self, other)
    #   Bitwise OR (|)                __or__(self, other)
    #   Bitwise XOR (^)               __xor__(self, other)
    #   Left Shift (<<)               __lshift__(self, other)
    #   Right Shift (>>)              __rshift__(self, other)


    # ==========================================
    # AUGMENTED BITWISE ASSIGNMENT OPERATORS
    # ==========================================
    #   Bitwise AND and Assign (&=)   __iand__(self, other)
    #   Bitwise OR and Assign (|=)    __ior__(self, other)
    #   Bitwise XOR and Assign (^=)   __ixor__(self, other)
    #   Left Shift and Assign (<<=)   __ilshift__(self, other)
    #   Right Shift and Assign (>>=)  __irshift__(self, other)


    # ==========================================
    # REFLECTED ARITHMETIC OPERATORS
    # ==========================================
    #   Reflected Add (+)             __radd__(self, other)
    #   Reflected Subtract (-)        __rsub__(self, other)
    #   Reflected Multiply (*)        __rmul__(self, other)
    #   Reflected Division (/)        __rtruediv__(self, other)
    #   Reflected Floor Division (//) __rfloordiv__(self, other)
    #   Reflected Modulus (%)         __rmod__(self, other)
    #   Reflected Power (**)          __rpow__(self, other)
    #   Reflected Matrix Multiply (@) __rmatmul__(self, other)


    # ==========================================
    # OTHER USEFUL SPECIAL METHODS
    # ==========================================
    #   Length (len(obj))             __len__(self)
    #   String (str(obj))             __str__(self)
    #   Representation (repr(obj))    __repr__(self)
    #   Get Item (obj[key])           __getitem__(self, key)
    #   Set Item (obj[key] = value)   __setitem__(self, key, value)
    #   Delete Item (del obj[key])    __delitem__(self, key)
    #   Membership (in)               __contains__(self, item)
    #   Callable (obj())              __call__(self, ...)