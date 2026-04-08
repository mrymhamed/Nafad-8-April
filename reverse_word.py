##Write a function reverse_word(word) that returns the reversed word.

def reverse_word(word):
    revname=""
    for i in range(len(word)-1,-1,-1):
        revname = revname+word[-i]
    return revname
    

print(reverse_word("word"))