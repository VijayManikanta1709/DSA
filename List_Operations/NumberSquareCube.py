n=int(input("Enter n lists :"))
l=[]
for i in range(n):
    li=[]
    x=int(input("Enter elements"))
    li.append(x)
    li.append(x**2)
    li.append(x**3)
    l.append(tuple(li))
print(l)

    