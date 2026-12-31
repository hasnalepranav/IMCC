import re
text = "My contact Number is 9370264043"
result = re.findall(r'\d+', text)
print(result)
