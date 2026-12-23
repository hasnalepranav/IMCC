import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the Iris dataset
sepal = sns.load_dataset('iris')
print(sepal.head())

# 1. Convert the sepal_length column of the Iris dataset into a NumPy array
total_np = sepal['sepal_length'].to_numpy()
print("Sepal_length:", total_np[:5])
print("Shape:", total_np.shape)