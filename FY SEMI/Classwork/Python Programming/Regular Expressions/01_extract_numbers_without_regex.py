text = "Call me at 9370264043 or 8421439898"
numbers = []
for word in text.split():
    if word.isdigit():
        numbers.append(word)
print(numbers)
