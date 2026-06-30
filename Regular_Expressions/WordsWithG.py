import re

text = "Hello Geeks for Geeks and king"

words = re.findall(r'\b[gG]\w+|\w+[gG]\b', text)

for word in words:
    print(word)

'''
text = "Hello Geeks for Geeks and king"

for word in text.split():
    if word.lower().startswith('g') or word.lower().endswith('g'):
        print(word)
        
'''