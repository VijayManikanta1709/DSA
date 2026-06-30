a=int(input())
b=int(input())
try:
    print(a+b)
    print(a*b)
    print(a//b)
except ZeroDivisionError:
    c=a//2
    print("B value must be greater than 0 so default value is",c)
    
    