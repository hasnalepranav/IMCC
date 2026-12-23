import seaborn as sns

# Load the Iris dataset
sepal = sns.load_dataset('iris')

# 2. Using Pandas, perform the following operations:
# a. Filter all records where petal_length is greater than 4.5
filtered_df = sepal[sepal['petal_length'] > 4.5]

# b. Display the filtered records
print("Filtered records:")
print(filtered_df)

# c. Count the number of flowers belonging to each species in the filtered dataset
species_counts = filtered_df['species'].value_counts()
print("\nFlower count per species:")
print(species_counts)