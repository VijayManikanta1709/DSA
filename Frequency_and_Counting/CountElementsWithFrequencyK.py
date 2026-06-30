d={}
c=0

a=list(map(int,input().split()))
for x in a:
    d[x]=d.get(x,0)+1
k=int(input())
for i in d:
    if d.get(i)==k:
        c+=1
print(c)