# count how many characters ,words,lines available in a given file

f=open("location.txt","r")
s=f.read()
c=0
l=w=1
for i in s:
    if i==" ":
        w+=1
        c+=1
    elif i=="\n":
        w+=1
        l+=1
    else:
        c+=1
print(l,w,c)
f.close()