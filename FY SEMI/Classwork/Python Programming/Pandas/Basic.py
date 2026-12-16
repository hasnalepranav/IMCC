import pandas as pd

data = {
    "Python" : [35,40,45,48],
    "DSA" : [38,40,42,46],
    "ADBMS" : [40,41,43,45],
    "NIT" : [39,42,43,45]
}

df = pd.DataFrame(data)

print(df)