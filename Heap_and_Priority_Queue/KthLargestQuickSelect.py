def kthlargest(a,l,h,k):
    pos=qselect(a,l,h)
    if pos == len(a)-k:
        return a[len(a)-k]
    elif pos<len(a)-k:
        return kthlargest(a,pos+1,h,k)
    else:
        return kthlargest(a,l,pos-1,k)

def qselect(a,l,h):
    pivot=a[h]
    ploc=l
    for j in range (l,h):
        if a[j] < pivot:
            t=a[j]
            a[j]=a[ploc]
            a[ploc]=t
            ploc+=1
    t=a[h]
    a[h]=a[ploc]
    a[ploc]=t
    return ploc

a=list(map(int,input().split()))
k=int(input())
if k<=len(a) and k>0:
    res=kthlargest(a,0,len(a)-1,k)
    print(res)
else:
    print("Invalid K value ")
