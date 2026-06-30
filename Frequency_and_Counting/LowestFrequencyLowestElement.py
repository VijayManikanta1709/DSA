d={}
li=[]
a=list(map(int,input().split()))
for x in a:
    d[x]=d.get(x,0)+1
mini=min(d.values())
for i in d:
    if d.get(i)==mini:
        li.append(i)
if len(li)>1:
    print(min(li))
else:
    print(*li)