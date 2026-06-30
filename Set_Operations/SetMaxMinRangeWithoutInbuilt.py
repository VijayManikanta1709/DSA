li=set(map(int,input().split()))
max=float('-inf')
min=float('inf')
for x in li:
    if x>max:
        max=x
for x in li: 
    if x<min:
        min=x
print(min,max,max-min)