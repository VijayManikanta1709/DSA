n=list(map(int,input("Enter elements : ").split()))
psum=[n[0]]
for i in range(1,len(n)):
     psum.append(psum[i-1]+n[i])
print(psum)
   