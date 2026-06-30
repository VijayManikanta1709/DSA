s=input().split()
res=""
for i in s:
    res+=i[0]+i[len(i)//2-1]+i[-1]
print(res)
