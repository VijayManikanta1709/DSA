m1=[]
m2=[]
m=int(input())
for i in range(m):
    l1=list(map(int,input().split()))
    m1.append(tuple(l1))
for i in range(m):
    l2=list(map(int,input().split()))
    m2.append(tuple(l2))
m1=tuple(m1)
m2=tuple(m2)
m3=[]
for i in range(m):
    l=[]
    for j in range(m):
        s=0
        for k in range(m):
            s+=m1[i][k]*m2[k][j]
        l.append(s)
    m3.append(l)
for x in m3:
    print(x)
            