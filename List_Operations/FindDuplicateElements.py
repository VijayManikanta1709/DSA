d={}
li=[]
a=list(map(int,input().split()))
for x in a:
    d[x]=d.get(x,0)+1
for i,z in d.items():
    if z>1:
        li.append(i)
print(li)