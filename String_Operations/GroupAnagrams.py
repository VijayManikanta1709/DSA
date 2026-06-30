d={}
l=list(map(str,input().split()))
for x in l:
    s="".join(sorted(x))
    if s not in d:
        d[s]=[x]
    else:
        d[s].append(x)
print(d)