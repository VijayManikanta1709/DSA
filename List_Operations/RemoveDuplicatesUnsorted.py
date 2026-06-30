n=list(map(int,input().split()))
li=[]
for x in n:
    if x not in li:
        li.append(x)
print(li)