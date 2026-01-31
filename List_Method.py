#list.append(element) : it adds element at the end
obj = ['Rida',18,91.75]
obj.append("29/04/2007")
print(obj)

#list.sort() : it sorts list into ascending order
grp = [34,8,4,21,99,3]
grp.sort()
print(grp)
grp.sort( reverse=True)
print(grp)

fruits = ['Mango','Strawberry','Grapes','Watermelon','Apple']
fruits.sort()
print(fruits)
fruits.reverse()
print(fruits)

#list.insert(index,element) : inserts element at specified index position.
#list.remove(element) : it removes the first occurence of the specified element.
#list.pop(index) : it deletes/removes element at specified index'th position. 
numbering = [9,3,5,1,7,4,8]
numbering.insert(0,0)
print(numbering)
numbering.remove(7)
print(numbering)
numbering.pop(2)
print(numbering)
numbering.