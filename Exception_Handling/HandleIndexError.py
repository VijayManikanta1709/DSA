li=list(map(int,input().split()))
try:
    print(sum(li))
    print(sum(li)//len(li))
    print(max(li))
    print(min(li))
    i=int(input("Enter a index value:"))
    print(li[i])
except IndexError:
    print("Index is more than list size not possible to access")