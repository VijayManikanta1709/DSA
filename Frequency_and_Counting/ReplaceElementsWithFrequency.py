d={}
l=[]
a=list(map(int,input().split()))
for x in a:
    d[x]=d.get(x,0)+1
for f in a:
    l.append(d.get(f))
print(l)
    