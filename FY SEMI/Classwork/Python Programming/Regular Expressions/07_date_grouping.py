import re
text = "2025-12-16"
pattern = r"(\d{4})-(\d{2})-(\d{2})"
result = re.search(pattern, text)
if result:
    print(result.group(0))
    print(result.group(1))
    print(result.group(2))
    print(result.group(2))
