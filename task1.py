import pandas as pd
import matplotlib.pyplot as plt

# Read dataset
df = pd.read_csv("dataset_file.csv", skiprows=4)

# Select Country Name and 2024 Population
population_2024 = df[["Country Name", "2024"]]

# Remove missing values
population_2024 = population_2024.dropna()

# Convert population to numeric
population_2024["2024"] = pd.to_numeric(population_2024["2024"])

# Get Top 10 countries by population
top10 = population_2024.sort_values(by="2024", ascending=False).head(10)

# Create bar chart
plt.figure(figsize=(12,6))
plt.bar(top10["Country Name"], top10["2024"])

plt.title("Top 10 Countries by Population (2024)")
plt.xlabel("Country")
plt.ylabel("Population")
plt.xticks(rotation=45)

plt.tight_layout()

# Save chart
plt.savefig("population_chart.png")

# Display chart
plt.show()