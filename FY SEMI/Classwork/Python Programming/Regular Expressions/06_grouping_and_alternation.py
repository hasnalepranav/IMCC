import re
text = "I like Python and Java"
pattern1 = r"Python|Java"
print(re.findall(pattern1, text))
