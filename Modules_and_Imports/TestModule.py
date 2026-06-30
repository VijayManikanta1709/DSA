import Calci
try:
    x,y=map(int,input().split())
    res1=Calci.add(x,y)
    print(res1)
    res3=Calci.multiply(x,y)
    print(res3)
    res4=Calci.subtract(x,y)
    print(res4)
    res2=Calci.divide(x,y)
    print(res2)

except ZeroDivisionError:
    print("Can't Divide Value")