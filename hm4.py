#WAP to ask the user to enter names of their 3 favourite movies & store them in a list.
m1 = input("Enter Your 1st Fav Pakistani Drama Name : ")
m2 = input("Enter Your 2nd Fav Pakistani Drama Name : ")
m3 = input("Enter Your 3rd Fav Pakistani Drama Name : ")
movies = []
movies.append(m1)
movies.append(m2)
movies.append(m3)
print(movies)

#WAP to check if a list contains a palindrome of elements. HINT : USE COPY() METHOD.
list = [2,7,2]
og = list.copy()
list.reverse()
if(og[0]==len(list)-1):
    if(og[1]==len(list)-2):
        if(og[2]==len(list)-3):
            print("List is Palindrome")
else:
    print("not palindrome")

