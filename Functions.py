#Function is a block of code.

# def func(a,b):
#     print(a+b)

# a = int(input("Enter 1st number : "))
# b = int(input("Enter 2nd number : "))
# func(a,b)

# WAP to find out the average of 3 numbers 
a = int(input("Enter 1st number : "))
b = int(input("Enter 2nd number : "))
c = int(input("Enter 3rd number : "))

def avg(a,b,c):
    store = (a+b+c)/3
    return store

print(avg(a,b,c))