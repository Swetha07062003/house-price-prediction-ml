import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/housing.csv")

print(df.head())
print(df.info())
print(df.describe())

# Histograms
df.hist(figsize=(10,8))
plt.savefig("images/histograms.png")

# Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.savefig("images/heatmap.png")

# Pairplot
sns.pairplot(df)
plt.savefig("images/pairplot.png")

print("EDA completed!")