import re
text = "PyThon123 Java456 C++"
print(re.findall(r'[A-Z]', text))
print(re.findall(r'[0-9]', text))
print(re.findall(r'[A-Za-z]+', text))
