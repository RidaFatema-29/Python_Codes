f = open("lecture7/trial.txt","r")
data = f.read()
print(data)
print(type(data))
f.close()

new = open("lecture7/try.txt","x")
store = new.write("Rida")
new.close()