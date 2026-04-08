##Write a function factorial(n) that returns factorial of a number.

def factorial(n):
    x = 1
    i = 1
    while i <= n:
        x = x * i
        i =i+ 1
    return x

print(factorial(4))