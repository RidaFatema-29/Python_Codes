#SET in Python
# Set is the collection of the unordered items. it means it's items cannot be access by index no. because it does not have indexes.
#Each element in the set must be unique & immutable. 
# NOTE : SETS ARE MUTABLE AND THE SET ELEMENTS ARE IMMUTABLE.
# in the set, we can store multiple values of different data types like (int, float, string, boolean, tuple) which are immutable.
# we cant store list and dictionaries into the set because these are mutable in nature.
# if set contains duplicate values then it'll simply ingores the duplicate value and return the remaining set. it will not generate an error in such a case.

collection = {1,2,3,4,"hello",87,4}
print(collection)
print(type(collection))
print(len(collection))
#here we used len function for counting total no. items stroed in the set.
#this len function also ignored the duplicate values and return the remaining count of items.

#if we want to create an empty set then we have to use the following syntax :-
store = set() #this set function will create an empty set.
print(type(store))