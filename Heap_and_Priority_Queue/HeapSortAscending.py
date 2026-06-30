import heapq
li=list(map(int,input().split()))
l=[]
heapq.heapify(li)
for i in range(len(li)):
    p=heapq.heappop(li)
    l.append(p)
print(*l)