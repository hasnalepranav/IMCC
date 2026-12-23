import numpy as np
import pandas as pd
import seaborn as sns

# Load the Iris dataset
sepal = sns.load_dataset('iris')

# 3. Statistical measures for all four numerical columns using NumPy
num_cols = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']

# Converting results into a DataFrame to display Mean, Median, and Standard Deviation
stats_df = pd.DataFrame({
    'Mean': [np.mean(sepal[col]) for col in num_cols],
    'Median': [np.median(sepal[col]) for col in num_cols],
    'Std Dev': [np.std(sepal[col]) for col in num_cols]
}, index=num_cols)

print("Statistical Summary (NumPy):")
print(stats_df)

# a. Group the dataset based on the species column
grouped_species = sepal.groupby('species')

# b. Calculate the average of all four numerical columns for each species
species_avg = grouped_species[num_cols].mean()
print("\nSpecieswise Averages:")
print(species_avg)

# c. Identify the species having the highest average petal length
highest_species = species_avg['petal_length'].idxmax()
highest_value = species_avg['petal_length'].max()
print(f"\nSpecies with highest average petal length: {highest_species} ({highest_value})")