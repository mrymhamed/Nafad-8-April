## This function return if number is prime or not
#@num is will check numbeis prime or not


def primeNum(num):
    if num<=0:
        return False
    prime = True
    i = 2
    while i < num:
        if num % i == 0:
            prime = False
            return prime
        i += 1
    return prime

print(primeNum(17))