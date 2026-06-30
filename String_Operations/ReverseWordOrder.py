s="Hello World From Python"
l=s.split()
v=l[::-1]
res=""
for i in range(len(l)):
    res=res+l[len(l)-i-1]+" "
print(res)
