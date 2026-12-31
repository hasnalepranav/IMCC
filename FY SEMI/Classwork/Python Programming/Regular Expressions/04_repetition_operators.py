import re
text = "a aa aaa aaaa b ab abb"
print(re.findall(r'a*', text))
print(re.findall(r'a+', text))
print(re.findall(r'a?', text))
