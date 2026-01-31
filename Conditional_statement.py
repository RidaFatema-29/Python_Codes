"""
CONDITIONAL STATEMENTS
1. if-elif-else 

syntax :-

if(condition):
    statement1
elif(condition):
    statement2
else:
    statementN
"""

#for example

# age = 15
# if(age<18):
#     print("Sorry !  You are under age and you are not eligible for voting.")
# else:
#     print("You are 18+. You are eligible for voting.")


# score = int(input("Enter your score = "))
# if(score<=49):
#     print("You Scored less than 50")
#     print("Your points = ",score)
# elif(score==50):
#     print("You Scored 50 points")
# else:
#     print("You Scored greater than 50")
#     print("Your points = ",score)

#WAP for Signal Light's Instructions

# signal = input("Enter Color of the Signal = ")
# if(signal=="red" or signal=="Red" or signal=="RED"):
#     print("Red = STOP")
# elif(signal=="yellow" or signal=="Yellow" or signal=="YELLOW"):
#     print("Yellow : Be carefull")
# elif(signal=="green" or signal=="Green" or signal=="GREEN"):
#     print("Green = You can GO")
# else:
#     print("INVALID SIGNAL COLOR")


#2.Nesting / nestedd if elif else
#if statement in another if statement

#for example :-

name = str(input("Enter Your Name = "))
nesting = int(input("Enter Your Age = "))
if(name == "Rida" or name == "RIDA" or name == "rida"):
    if(nesting<=17):
        print("Rida, You can't drive")
    else:
        print("Rida, You can drive")
else:
    print("SORRY , You are not registered")