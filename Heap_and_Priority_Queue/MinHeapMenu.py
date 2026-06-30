import heapq
li=[]
heapq.heapify(li)
while True:
    print("1.ADD ELEMENT")
    print("2.DELETE ELEMENT")
    print("3.FIND MINIMUM ELEMENT")
    print("4.EXIT")
    ch=int(input())
    match ch:
        case 1:
            p=int(input("Enter Element to add : "))
            heapq.heappush(li,p)
            print(li)
        case 2:
            heapq.heappop(li)
            print(li)
        case 3:
            print("The minimum element is ",li[0])
        case 4:
            exit()
        case _:
            print("Invalid Input")