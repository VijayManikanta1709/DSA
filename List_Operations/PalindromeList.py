n=list(map(str,input().split()))
i=0
j=len(n)-1
while i<j:
    if(n[i]!=n[j]):
        print("Not Palindrome")
        break
    
    i+=1
    j-=1   
else:
    print("Palindrome")