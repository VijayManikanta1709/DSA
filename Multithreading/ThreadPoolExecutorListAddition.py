import threading
import time
import concurrent.futures
def add(x,y):
    return x+y
l1=[1,2,3,4,5]
l2=[10,20,30,40,50]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as e:
    res=e.map(add,l1,l2)
    print(list(res))
    