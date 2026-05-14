file=open("copy.txt","r")
total=0
for i in file:
    total+=int(i)
print(total)
file.close()