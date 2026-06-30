n=int(input())
d={}
for i in range(n):
    k,v=input().split()
    d[k]=int(v)
print(d)
d1=dict(sorted(d.items(),key=lambda x:x[0]))
d2=dict(sorted(d.items(),key=lambda x:x[1]))
print(d1)
print(d2)