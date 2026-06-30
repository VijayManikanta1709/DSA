li=list(map(int,input().split()))
k=int(input())
t=tuple(sorted(li))
l1=[]
l2=[]
for i in range(k):
    l1.append(t[i])
    l2.append(t[len(t)-i-1])
print(l1)
print(l2)
