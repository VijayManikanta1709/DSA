def enqueue(x):
     queue.append(x)
     print(queue)
def dequeue():
    print(queue.pop(0))
    print(queue)
def front():
    return queue[0]
def rear():
    return queue[-1]
def size():
    if len(queue)==0:
        return 0 
    return len(queue)
queue=[]
while True:
    print("MENU:")
    print("1.Enqueue")
    print("2.Dequeue")
    print("3.Front")
    print("4.Rear")
    print("5.Size")
    print("6.Exit")
    
    ch=int(input())
    match ch:
        case 1:
            x=int(input())
            enqueue(x)
        case 2:
            dequeue()
        case 3:
            print(front())
        case 4:
            print(rear())
        case 5:
            print(size())
        case 6:
            break
        case _:
            print("Invalid input")
