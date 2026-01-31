i = 1
while i<=10 :
    print("ascending order",i)
    i += 1

count = 10
while count>0 :
    print("descending order",count)
    count -=1

#print numbers from 1 to 100 :

num = 1
while num<=100 :
    print(num)
    num=num+1

#print numbers from 100 to 1 :
n = 100
while n>0 :
    print(n)
    n = n -1

# print the multipication table of a number n.
no = int(input("Enter a number : "))
index = 1
while index <=10 :
    print(index," : ", no*index)
    index = index + 1

#print the elements of the following list using loop :
#[1,4,9,19,25,36,49,64,81,100]

nums = [1,4,9,16,25,36,49,64,81,100]
length = len(nums)
print("Total no. of numbers : ",length)
idx = 0 
while idx < length :
    print(nums[idx])
    idx = idx+1

#Search for a number x in this tuple using loop.
digits = (1,4,9,16,25,36,49,64,81,100)
x = int(input("Enter a number for searching : "))
indx = 0
while indx < len(digits) :
    if (digits[indx] == x) :
        print("Match is Found at the ",indx, " position")
    else :
        print("Finding...")
    indx = indx + 1
