#function table(n) that prints multiplication table of a number

def table(n):
    for i in range(1,13):
        print(n,"x",i,"=",i*n)
        
        
number=int(input("Please Enter a number : "))

table(number)
        
    