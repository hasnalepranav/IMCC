import pandas as pd 

# Understanding series 

marks = pd.Series([98,89,93,97])
print(marks)


# Creating series with custom index 

marks = pd.Series(
    [98,89,93,97],
    ["Om","Ram","Ansh","Krish"]
    )

print(marks)

print(marks["Om"])

print(marks[["Om","Krish"]])