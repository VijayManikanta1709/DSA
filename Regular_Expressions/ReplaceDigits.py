import re

text = input("Enter text: ")

result = re.sub(r'[0-9]','####', text)

print(result)