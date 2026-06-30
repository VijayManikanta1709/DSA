import math
def prime(n):
    while n%2==0:
        li.append(2)
        n=n//2
    for i in range(3,int(math.sqrt(n))+1,2):
        while n%i==0:
            li.append(i)
            n=n//i
    if n>2:
        li.append(n)
n=int(input())
li=[]
res=prime(n)
s=set(li)
print(s)