n=int(input())
d={}
for i in range(n):
    sn,sc=input().split()
    d[sn]=int(sc)
k=input()
print(d[k])
val=d.values()
x=max(val)
for j in d:
    if d[j]==x:
        print(j)
    

    