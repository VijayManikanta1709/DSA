import heapq
li=list(map(int,input().split()))
l=[]
heapq._heapify_max(li)
for i in range(len(li)):
    p=heapq._heappop_max(li)
    l.append(p)
print(*l)