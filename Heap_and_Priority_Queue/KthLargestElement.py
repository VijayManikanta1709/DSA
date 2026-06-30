import heapq
li=list(map(int,input().split()))
li.sort(reverse=True)
heapq._heapify_max(li)
k=int(input())
print(li[k-1])