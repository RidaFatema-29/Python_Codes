#range function returns a sequence of numbers, starting from 0 by default, and increments by 1(by default) , and stops before the specified number.
#syntax : range(start?, stop, step)

for i in range(10) :
    print(i)

for i in range(1, 5) :
    print(i)

for i in range(1, 10, 2) :
    print(i)

print(range(5))

seq = range(5)
print(seq[0])
print(seq[1])
print(seq[2])
end = len(seq)-1
print(seq[end])

for i in range(10) :
    print(i)

#print numbers from 100 to 1
for i in range(100,0,-1) :
    print(i)

#print the multiplication table of a number n.
a = int(input("Enter a nuber = "))
for i in range(1,11):
    print(a*i)