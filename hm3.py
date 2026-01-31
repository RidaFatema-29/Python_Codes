#Grade students based on marks

# m = int(input("Enter your marks =  "))
# if(m>=90):
#     print("Grade : A")
# elif(m<90 and m>=80):
#     print("Grade : B")
# elif(m<80 and m>=70):
#     print("Grade : C")
# elif(m<70):
#     print("Grade : D")

#WAP to check if a number entered by the user is odd or even

num = int(input("Enter a number : "))
if(num%2==0):
    print(num," is Even number. ")
else:
    print(num," is Odd number.")

#WAP to find the greatest of 3 numbers entered by the user.
a = int(input("Enter 1st number = "))
b = int(input("Enter 2nd number = "))
c = int(input("Enter 3rd number = "))
if(a>b and a>c):
    print("a = ",a," is greatest number.")
elif(b>a and b>c):
    print("b = ",b," is greatest number.")
else:
    print("c = ",c," is greatest number.")

#WAP to check if a number is a multiple of 7 or not.

number = int(input("Enter a number = "))
if(number%7==0):
    print(" The given number is multiple of 7.")
else:
    print(" The given number is not multiple of 7.")