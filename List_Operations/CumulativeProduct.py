l=list(map(int,input("Enter Elements :").split()))
cpro=[l[0]]
for i in range(1,len(l)):
    cpro.append(cpro[i-1]*l[i])
print(cpro)