import re
l=list(map(str,input().split()))
li=[]
p1="^r.*o$"
for word in l:
    if re.search(p1,word):
        li.append(word)
print(li)
print(len(li))