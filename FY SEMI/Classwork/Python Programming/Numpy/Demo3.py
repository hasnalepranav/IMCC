import numpy as np

#2d array
marks = np.array([
    [57,78,43,12],
    [78,45,32,75],
    [98,45,78,98],
    [89,78,90,87],
    [76,67,78,87]
])
print(marks)



#aggregation functions
print(marks.sum())
print(marks.mean())
print(marks.min())
print(marks.max())

#axis operations
print(marks.mean(axis=0))  #subject wise average = column wise
print(marks.mean(axis=1))  #student wise avg = row wise