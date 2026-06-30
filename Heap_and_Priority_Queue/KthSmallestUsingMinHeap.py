import heapq
li=list(map(int,input().split()))
heapq.heapify(li)
k=int(input())
print(heapq.nsmallest(k,li)[-1])