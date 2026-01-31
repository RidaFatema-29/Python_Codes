#Recursion : when a function calls itself repeatedly.
#Recursive function
def show(n):
    if(n==0):
        return 
    print(n)
    show(n-1)
    print("End")

show(5)

#Factoridal program

def fact(r):
    if(r==0 or r==1):
        return 1
    else:
        return r * fact(r-1)

print(fact(5))