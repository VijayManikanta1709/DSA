n=int(input())
d={}
for i in range(1,n+1):
    k="Item"+str(i)
    name=input()
    price=input()
    quantity=int(input())
    d1={'name':name,'price':price,'quantity':quantity}
    d[k]=d1
while True:
    print("MENU")
    print("1.BY NAME")
    print("2.BY PRICE")
    print("3.BY QUANTITY")
    print("4.BY NAME AND PRICE")
    print("5.BY NAME AND QUANTITY")
    print("6.BY PRICE AND QUANTITY")
    print("7.BY PRICE,QUANTITY AND NAME")
    print("8.Exit")
    ch=int(input())
    match ch:
        case 1:
            print(d)
            print(dict(sorted(d.items(),key=lambda x:x[1]['name'])))
            print(dict(sorted(d.items(),key=lambda x:x[1]['name'],reverse=True)))
        case 2:
            print(d)
            print(dict(sorted(d.items(),key=lambda x:x[1]['price'])))
            print(dict(sorted(d.items(),key=lambda x:x[1]['price'],reverse=True)))
        case 3:
            print(d)
            print(dict(sorted(d.items(),key=lambda x:x[1]['quantity'])))
            print(dict(sorted(d.items(),key=lambda x:x[1]['quantity'],reverse=True)))
        case 4:
            print(d)
            print(dict(sorted(d.items(),key=lambda x:(x[1]['name'],x[1]['price']))))
            print(dict(sorted(d.items(),key=lambda x:(x[1]['name'],x[1]['price']),reverse=True)))
        case 5:
            print(d)
            print(dict(sorted(d.items(),key=lambda x:(x[1]['name'],x[1]['quantity']))))
            print(dict(sorted(d.items(),key=lambda x:(x[1]['name'],x[1]['quantity']),reverse=True)))
        case 6:
            print(d)
            print(dict(sorted(d.items(),key=lambda x:(x[1]['price'],x[1]['quantity']))))
            print(dict(sorted(d.items(),key=lambda x:(x[1]['price'],x[1]['quantity']),reverse=True)))
        case 7:
            print(d)
            print(dict(sorted(d.items(),key=lambda x:(x[1]['price'],x[1]['quantity'],x[1]['name']))))
            print(dict(sorted(d.items(),key=lambda x:(x[1]['price'],x[1]['quantity'],x[1]['name']),reverse=True)))
        case 8:
            exit()
        case _:
            print("INVALID CHOICE")  
    