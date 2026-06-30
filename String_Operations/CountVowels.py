vowels='aeiou'
s=input()
low=s.lower()
c=0
for i in low:
    if i in vowels:
        c+=1
print(c)
