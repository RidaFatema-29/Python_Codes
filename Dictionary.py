# Dictionaries are used to store data values in key:value pairs 
#They are unordered, mutable(changable) & don't allow duplicate keys

dic = {
    "name" : "Rida",
    "Aggregate" : 91.75,
    "P-Year" : "2025",
    "Skills" : ("C","C++","Java","JavaScript","PHP","DBMS","SQL")
}
print(dic)
print(dic["name"])
print(type(dic))
print(dic["Skills"])
dic["Surname"] = "Patel"
print(dic)

# we can create an empty dictionary also.

#Nested Dictonary :-

student = {
    "name" : "Rida Patel",
    "subjects" : {
        "java" : 92,
        "PHP" : 89,
        "JavaScript" : 97,
        "C++" : 98
    }
}

print(student)
print(student["name"])
print(student["subjects"]["C++"])