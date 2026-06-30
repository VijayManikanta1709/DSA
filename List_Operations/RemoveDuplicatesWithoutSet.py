li=list(map(int,input().split()))
l=[]
for x in li:
    if x not in l:
        l.append(x)
print(l)