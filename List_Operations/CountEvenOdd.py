l=list(map(int,input("Enter Elements : ").split()))
c=0
o=0
for i in range(1,len(l)+1):
    if l[i-1]%2==0:
        c+=1
    else:
        o+=1
print("Even",c)
print("Odd",o)