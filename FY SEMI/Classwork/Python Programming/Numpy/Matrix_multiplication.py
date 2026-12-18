import numpy as np 

A = np.array([
    [1,2],
    [3,4]
])

B = np.array([
    [5,6],
    [7,8]
])

print("Matrix A :- \n",np.array(A))
print("Matrix B :- \n",np.array(B))

# Element-wise multiplication

print("Dot multiplication :- \n",A * B)


#Cross Multiplication 

print("Cross multiplication :- \n",A @ B)
