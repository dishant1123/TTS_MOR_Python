
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Generate population sales data
np.random.seed(42)  #  5 6 8 10 ---->
population = np.random.exponential(
    scale=2000,
    size=10000
)
# Step 2: Calculate population statistics
population_mean = np.mean(population)
population_std = np.std(population)
print("Population Mean:", population_mean)
print("Population Standard Deviation:", population_std)

# Step 3: Repeated random sampling
sample_means = []
for i in range(1000):
    sample = np.random.choice(
        population,
        size=30,
        replace=True
    )
    sample_mean = np.mean(sample)
    sample_means.append(sample_mean)

# Step 4: Convert into DataFrame
df = pd.DataFrame({
    "Sample_Mean": sample_means
})

# Step 5: Display results
print(df.head())
print("Mean of Sample Means:", df["Sample_Mean"].mean())

# Step 6: Visualize distribution
plt.figure(figsize=(10, 5))
sns.histplot(
    df["Sample_Mean"],
    bins=30,
    kde=True
)
plt.axvline(
    population_mean,
    color="red",
    linestyle="--",
    label="Population Mean"
)
plt.title("Central Limit Theorem - Sampling Distribution")
plt.xlabel("Sample Means")
plt.ylabel("Frequency")
plt.legend()
plt.show()



