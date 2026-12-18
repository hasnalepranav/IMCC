import numpy as np

h_rate = np.array([
    [72,76,80],
    [80,85,90],
    [65,78,88]
])

print(h_rate)

print("Average Heart rate : ",h_rate.mean(axis=0))

print("Each patient's max heart rate : ", h_rate.max(axis=1))