li=list(map(int,input().split()))
mini=secondmin=float('inf')
maxi=secondmax=float('-inf')

for x in li:
    if x>maxi:
        secondmax=maxi
        maxi=x
    elif maxi>x>secondmax:
        secondmax=x
print(secondmax)

for x in li:
    if x<mini:
        secondmin = mini
        mini=x
    elif mini<x<secondmin:
        secondmin=x
print(secondmin)
    