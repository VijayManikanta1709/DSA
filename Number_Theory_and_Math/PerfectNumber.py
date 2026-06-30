n=int(input("Enter a number n :"))
s=0
original_n=n
for i in range(1,n):
    if n%i==0:
        s+=i
if s==original_n:
    print("Perfect Number")
else:
    print("Not Perfect Number")