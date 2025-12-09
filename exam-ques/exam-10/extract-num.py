f=open("location.txt","r")
s=f.read()
for i in s:
    if i.isdigit():
        print(i)
        