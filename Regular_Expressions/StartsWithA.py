import re
s = input()
words = s.split()
p1 = r"^a"
for word in words:
    if re.search(p1, word):
        print(word)