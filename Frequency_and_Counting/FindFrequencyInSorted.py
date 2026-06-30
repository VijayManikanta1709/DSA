d={}
a=list(map(int,input().split()))
for x in a:
    d[x]=d.get(x,0)+1
print(dict(sorted(d.items(),key=lambda x:x[0])))