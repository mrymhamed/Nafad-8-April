##This program Will put the string in a box:

def boxString(content):
    n=len(content)
    print("-" * (n+4))
    print("!",content,"!")
    print("-" * (n+4))

boxString("Maryam")