
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load dataset
df = pd.read_csv("population.csv")

# Display dataset information
print("Population Dataset:")
print(df)
os.makedirs("outputs", exist_ok=True)

# Set visualization style
sns.set_style("whitegrid")

# 1. Histogram - Age Distribution
plt.figure(figsize=(8, 5))
plt.hist(df["Age"], bins=8, edgecolor="black")
plt.title("Population Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Records")
plt.savefig("outputs/age_distribution.png")
plt.show()

# 2. Bar Chart - Gender Distribution
plt.figure(figsize=(8, 5))
sns.countplot(data=df, x="Gender")
plt.title("Gender Distribution")
plt.xlabel("Gender")
plt.ylabel("Number of Records")
plt.savefig("outputs/gender_distribution.png")
plt.show()

print("Task 1 completed successfully!")


# 3. Population by Age
plt.figure(figsize=(9, 5))

sns.barplot(
    data=df,
    x="Age",
    y="Population",
    hue="Gender"
)

plt.title("Population by Age and Gender")
plt.xlabel("Age")
plt.ylabel("Population")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("outputs/population_by_age.png")
plt.show()

print("All three charts generated successfully!")

