##Write a function sum_squares(n) that returns 1^1 + ... + n^n .

def sum_squares(n):
    i=0
    total=0
    for i in range(1,n+1):
        print(n,"^",i,"=",i**n)
        total = total+(i**i)
            
    return total

sum_squares(4)
