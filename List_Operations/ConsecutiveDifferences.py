li=list(map(int,input("Enter Elements : ").split()))
dif=[]
for i in range(len(li)-1):
    dif.append(li[i]-li[i+1])
print(dif)