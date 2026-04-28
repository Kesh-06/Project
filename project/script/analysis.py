import pandas as pd

df = pd.read_csv("data.csv")

print(df.head())
print(df.info())
print(df.describe())

print("Missing values:\n", df.isnull().sum())

import matplotlib.pyplot as plt

# Bar Chart
df.groupby("City")["Salary"].mean().plot(kind='bar')
plt.title("Average Salary by City")
plt.savefig("bar_chart.png")
plt.show()

# Histogram
df["Salary"].plot(kind='hist', bins=5)
plt.title("Salary Distribution")
plt.savefig("histogram.png")
plt.show()