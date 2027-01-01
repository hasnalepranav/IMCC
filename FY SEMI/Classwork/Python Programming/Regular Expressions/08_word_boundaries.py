import re
text = "cat category scatter cat"
print(re.findall(r'\bcat\b', text))
