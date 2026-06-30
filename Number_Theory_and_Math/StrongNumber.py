def fact(x):
    if x==1:
        return 1
    return x*fact(x-1)

n=int(input("Enter a number :"))
s=0
original_n=n
while n!=0:
    digit = n%10
    s+=fact(digit)
    n=n//10
if s==original_n:
    print("Strong Number")
else:
    print("Not a Strong Number")
