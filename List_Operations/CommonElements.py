a=list(map(int,input().split()))
b=list(map(int,input().split()))
li=[]
for x in a :
    if x in b:
        li.append(x)
print(li)