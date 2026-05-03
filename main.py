import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("netflix_titles.csv")

# Show first 5 rows
print("Dataset Preview:")
print(df.head())

# -------------------------------
# 1. Movies vs TV Shows
# -------------------------------
plt.figure()
sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows on Netflix")
plt.xlabel("Type")
plt.ylabel("Count")
plt.show()

# -------------------------------
# 2. Top Countries
# -------------------------------
plt.figure()
df['country'].value_counts().plot(kind='bar')
plt.title("Top Countries Producing Content")
plt.xlabel("Country")
plt.ylabel("Number of Shows")
plt.show()

# -------------------------------
# 3. Content Release Trend
# -------------------------------
plt.figure()
df['release_year'].value_counts().sort_index().plot()
plt.title("Content Release Trend Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Shows")
plt.show()