i = 1
while i<=5 :
    print(i)
    if(i==3):
        break
    i+=1

print("Loop Ended")

x = 1
while x <= 10 :
    if(x==3):
        x += 1
        continue
    print(x)
    x = x+1


n = 0
while n<=50 :
    if(n%2==0) :
        n += 1
        continue
    print(n)
    n+=1