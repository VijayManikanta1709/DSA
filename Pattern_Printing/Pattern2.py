n=int(input())
fib = [0,1]
for i in range(2,n):
    fib.append(fib[i-1]+fib[i-2])
for i in range(n):
    for j in range(i+1):
        print(fib[j],end="")
    print()