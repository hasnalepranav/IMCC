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

#array properties
print("--------------Array Properties-------------------")
print("Array Dimension :",marks.ndim)
print("Array Size :",marks.shape)
print("Total Array Elements : ",marks.size)
print("Array Data-Type :",marks.dtype)


#indexing and slicing
print(marks[0])   #marks for first student
print(marks[:,0])  #marks for first subject(column)
print(marks[:,1])  #marks for second subject(column)
print(marks[1,2])  #marks for 2nd student(row) 3rd subject(col)
print(marks[0:2,:])  #marks of first two students 


#mathematical operations on array
print(marks)
print(marks+5)
print(marks*2)
print(marks-10)
print(marks/5)