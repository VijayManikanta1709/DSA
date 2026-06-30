l=list(map(int,input().split()))
n=int(input())
n=n%len(l)
print(l[-n:]+l[:-n])