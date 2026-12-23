import matplotlib.pyplot as plt
import seaborn as sns

# Load the Iris dataset
sepal = sns.load_dataset('iris')

# 4. Create a bar graph to compare the average petal length of the three species
# a. Calculate the average petal length for each species using Pandas
avg_petal_length = sepal.groupby('species')['petal_length'].mean()
print(avg_petal_length)

# b & c. Create a bar graph using Matplotlib with different colours for each species
colors = ['blue', 'green', 'yellow']
plt.figure(figsize=(7, 5))
plt.bar(avg_petal_length.index, avg_petal_length.values, color=colors)

# d. Add a suitable title, X-axis label, and Y-axis label
plt.title('Average Petal Length by Iris Species')
plt.xlabel('Iris Species')
plt.xticks(rotation=30)
plt.ylabel('Average Petal Length (cm)')
plt.yticks(rotation=50)
plt.show()