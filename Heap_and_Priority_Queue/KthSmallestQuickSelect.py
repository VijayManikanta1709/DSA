def kthsmallest(a,l,h,k):
    pos=qselect(a,l,h)
    if pos == k-1:
        return a[k-1]
    elif pos<k-1:
        return kthsmallest(a,pos+1,h,k)
    else:
        return kthsmallest(a,l,pos-1,k)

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
res=kthsmallest(a,0,len(a)-1,k)
print(res)
