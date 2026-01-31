data = set()

print(type(data))
data.add(4) #add method adds new element in the set.
data.add(8) #it can add a duplicate element in the set but also ignored.
data.add(8)
print(data)
data.remove(8) #remove method removes an element from the set.
# and if you pass an element which is not present in the set then it will generate an error.
data.add((1,2,4))
data.add("Rida")
print(data)

#now, if we want to clear the set it means to delete all items of the set then we have to use clear() method.
data.clear()
print(data)
print(len(data))

#pop() method : this method is use for removing a random item from the set.
#another use of pop method is, it will generate an random item from the set.

dataset = {"java", "python", "javascript", "c++", "php"}
print(dataset.pop())

# two main methods of set :

#set.union(set2) : combines both set values (ignores duplicate values) & return a new set.
#set.intersection(set2) : combines both set and returns the common values only.

set1 = {1,2,3,4}
set2 = {3,4,2,5}
print(set1.union(set2))
print(set1.intersection(set2))