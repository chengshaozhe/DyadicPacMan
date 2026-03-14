import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load the dataset from the provided file path
file_path = 'synpair50_test-csz.csv'
data = pd.read_csv(file_path)

# Convert 'None' to a string since it's being interpreted as a null value
data['condition'] = data['condition'].astype(str)

# Plotting the histogram
plt.figure(figsize=(10, 6))
ax = sns.histplot(data['condition'], discrete=True, kde=False)
ax.bar_label(ax.containers[1])

plt.xlabel('Condition')
plt.ylabel('Count')
plt.title('Histogram of Conditions')

plt.show()