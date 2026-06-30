import heapq
li=[]
heapq._heapify_max(li)
while True:
    print("1.ADD ELEMENT")
    print("2.DELETE ELEMENT")
    print("3.FIND MINIMUM ELEMENT")
    print("4.DISPLAY")
    print("5.EXIT")
    ch=int(input())
    match ch:
        case 1:
            p=int(input("Enter Element to add : "))
            heapq.heappush(li,-p)
        case 2:
            heapq.heappop(li)
        case 3:
            print("The maximum element is ",-li[0])
        case 4:
            print([-p for p in li])
        case 5:
            exit()
        case _:
            print("Invalid Input")