li=[]
n=int(input())
for i in range(1,n):
    if n%i==0:
        li.append(i)
li.append(n)
max=float('-inf')
min=float('inf')
for x in li:
    if x>max:
        max=x
for x in li: 
    if x<min:
        min=x
print(li)
print(len(li),min,max)