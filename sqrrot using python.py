##This program check if the number is has perfect sqr root or not and if it is True it return the number that is squred 



import math

def sqrRot(num):
    num1 = math.sqrt(num)
    if num1.is_integer():
        print("This is a sqrt of :", num1)
        return True
    else:
        print("Not a perfect sqr")
        return False

s1 = sqrRot(8)
print(s1)