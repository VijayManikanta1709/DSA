l=list(map(int,input("Enter elements : ").split()))
l.sort()
print(l)
c=0
max=0
for i in range(1,len(l)):
    if l[i-1]+1 == l[i]:
        c+=1
        if c>max:
            max=c
    elif l[i-1]==l[i]:
        continue
    else:
        c=0
print(max+1)
    