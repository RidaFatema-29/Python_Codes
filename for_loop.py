# for loop :-

items = [1,3,5,7,9,11]
for i in items : 
    print(i)

group = ("Rida", "Sahil", "Gaurav", "Hitesh", "Om", "Satyam", "Siddhesh","Pradip","Gaurav")
for member in group :
    if(member == "Hitesh"):
        continue
    print(member)

string = 'SandipPolytechnic'
for char in string :
    print(char)


# print the elements of the following list using a loop : 
nums = [1,4,9,16,25,36,49,64,81,100]
for i in nums :
    print(i)

#Search for a number x in this tuple using loop :
x = int(input("Enter a number = "))
tup =(1,4,9,16,25,36,49,64,81,100)
for n in tup :
    if(n==x) :
        print("Entered number is found.")
        break
