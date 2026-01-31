"""String is data type that stores a sequence of characters.
basic operations :-
- concatenation 
   "hello"+"world" ---> "helloworld"

- length of string :-
    len(str)
"""

str1 = "this is a string"
str2 = 'ridapatel'
str3 = """this is also a string"""

#escape sequence character

str4 = "this is a string.\n we are creating it in python.\n\n"
print(str4)
#\n :- it is use for new line

str5 = "this is a second string.\t we are creating it in python."
print(str5)
#\t :- it is use for tab space


#Concatenation 
print("\n")
a = "Rida"
b = "Fatema"
print(a+b)

#Length function 
print("\n")
ptr = "Ridafatema Faisal Patel"
print(len(ptr))

#Indexing
#we can access any character of the string.
obj = "Dnyaneshwar pawar"
print(obj[0])

#Slicing :- Accessing parts of a string
#str[ starting_index : ending_index ]
"""
str[ : 4] is same as str[0 :4]
str[1:] is same as str[1:len(str)]
"""

str1 = "She loves him"
slicing = str1[3 : 9]
print(slicing)

print(str1[1:])
print(str1[:3])

#Slicing 
#- negative index

exp = "apple"
print(exp[-3:-1])