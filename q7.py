file=open("data.txt","r")
for i in file:
    if "Python" in i:
        print(i)
file.close()