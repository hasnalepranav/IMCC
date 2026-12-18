import numpy as np

marks = np.array([78,96,89,92,68])
average = marks.mean()
print("Average : ",average)


#array creation function

print("Array with all zero elements : ")
print(np.zeros((3,3)))  #2d array with all zero elements

print("Array with all one elements : ")
print(np.ones((3,4)))   #2d array with all 1 elements

print("Array with elements from 1 to 10")
print(np.arange(1,11))  #array with elements from 1 to 10

print("Generate evenly spaced numbers between 1 to 100 : ")
print(np.linspace(0,100,5)) #generate evenly spaced numbers