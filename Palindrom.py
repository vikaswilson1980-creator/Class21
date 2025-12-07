def palindrome(r):
    p=len(r)-1
    s=0
    while (s<p):
        if (r[s]!= r[p]):
            return False
        s+=1
        p-=1
    return True
r=(1,2,3,3,2,1)
if (palindrome(r)):
    print("the tuple is flip flop")
else:
    print("Tuple is not flip flop")
