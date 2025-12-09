# file contains all student details like id,name,dept,marks.Display all cse department student details
f=open("location.txt","r")
s=f.readlines()
for i in s:
    cols=i.strip().split(" ")
    if cols[2]=="cse":
        print(i)
f.close()