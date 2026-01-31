friends = ["Rida","Sahil","Gaurav","Om","Satyam","Siddhesh","Pradip"]

def length(list):
    print(len(list))
    return 0 

length(friends)

#WAF to print the elements of a list in a single line.
gang = ["Rida","Sahil","Gaurav","Om","Satyam","Siddhesh","Pradip"]
 
def func(lists):
    save = len(lists)-1
    i= 0
    while (save>=0):
        print(lists[i], end=" ")
        i+=1
        save-=1

func(gang)

#WAF to find the factorial of n.
print()
no = int(input("Enter a number = "))

def fact(n):
    calc = 1
    for i in range(1, n+1):
        calc *= i
    print(calc)    
        

fact(no)

#WAF to convert USD to INR.
usd = int(input("Enter USD : "))
def convert(dollar):
    inr = 86
    print(dollar*inr)

convert(usd)

#WAF to take an input(number) through a function and check whether it is odd or even.
def checking():
    num = int(input("Enter a Number : "))
    if(num%2==0):
        print("EVEN")
    else:
        print("ODD")

checking()