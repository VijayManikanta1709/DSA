li=["Tharun","Tarun","Tharunkumari","Thanush"]
res=" "
li.sort()
i=0
s1=li[0]
s2=li[-1]
while i<len(s1):
    if s1[i] == s2[i]:
        res=res+s1[i]
        i+=1
    else:
        break
print(res)