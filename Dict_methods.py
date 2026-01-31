#dic.keys() : it returns all the keys of the dictionary.
#we can find out the length of the dict just by using len().


dic = {
    "flower" : "Rose",
    "animal" : "Horse"
}

print(dic.keys())

#we can type cast it into a list :
print(list(dic.keys()))


#dic.values() : it returns all the values of dictionary.

print(dic.values())

#dic.items() : it returns all keys and values pairs as tuples.
print(dic.items())

#here we can display only one pair from the dictionary.
pairs = list(dic.items())
print(pairs[0])

#dic.get() : it returns the key according to value.
print(dic.get("flower"))
print(dic.get("day"))

#dic.update() : it inserts the specified items to the dictionary.
dic.update({"festival" : "Eid"})
print(dic)

new_dic = {"data" : "person"}
dic.update(new_dic)
print(dic)