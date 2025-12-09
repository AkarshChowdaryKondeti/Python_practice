# reverse the entire content of a file
f=open("location.txt","r")
s=f.read()
f.close()
f=open("location.txt","w")
f.write(s[::-1])
f.close()