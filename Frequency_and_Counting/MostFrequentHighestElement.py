d={}
li=[]
a=list(map(int,input().split()))
for x in a:
    d[x]=d.get(x,0)+1
maxi=max(d.values())
for i in d:
    if d.get(i)==maxi:
        li.append(i)
print(max(li))