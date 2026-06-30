import heapq
li=list(map(int,input().split()))
heapq._heapify_max(li)
print(li[0])