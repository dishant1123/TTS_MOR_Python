
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

# Step 1: Load dataset
import pandas as pd
data = {
    "Day": range(1, 11),
    "Before_Discount": [
        12000, 13500, 11800, 14000, 12500,
        13000, 11500, 14500, 12800, 13200
    ],
    "After_Discount": [
        14500, 15200, 14000, 16500, 15000,
        15800, 13900, 17000, 15500, 16000
    ]
}

df = pd.DataFrame(data)
df.to_csv("discount_sales.csv", index=False)
print(df)

df = pd.read_csv("discount_sales.csv")
print(df.head())

# Step 2: Calculate average sales
before_mean = df["Before_Discount"].mean()
after_mean = df["After_Discount"].mean()
print("Average Sales Before:", before_mean)
print("Average Sales After:", after_mean)

# Step 3: Calculate sales difference
df["Difference"] = (
    df["After_Discount"] - df["Before_Discount"]
)
print("Average Increase:", df["Difference"].mean())

# Step 4: Define hypotheses
# H0: After sales <= Before sales
# H1: After sales > Before sales

# Step 5: Perform paired t-test
t_stat, p_value = stats.ttest_rel(
    df["After_Discount"],
    df["Before_Discount"],
    alternative="greater"
)

print("T-statistic:", t_stat)
print("P-value:", p_value)

# Step 6: Set significance level
alpha = 0.05

# Step 7: Decision
if p_value < alpha:
    print("Reject Null Hypothesis")
    print("Discount significantly increased sales")
else:
    print("Fail to Reject Null Hypothesis")
    print("No sufficient evidence of sales increase")

# Step 8: 95% Confidence Interval
differences = df["Difference"]
confidence_interval = stats.t.interval(
    confidence=0.95,
    df=len(differences)-1,
    loc=differences.mean(),
    scale=stats.sem(differences)
)
print("95% Confidence Interval:", confidence_interval)

# Step 9: Visualization
plt.figure(figsize=(8, 5))
plt.plot(df["Day"], df["Before_Discount"],
         marker="o", label="Before Discount")
plt.plot(df["Day"], df["After_Discount"],
         marker="o", label="After Discount")
plt.xlabel("Day")
plt.ylabel("Sales Amount (₹)")
plt.title("Sales Before vs After Discount")
plt.legend()
plt.grid()
plt.show()
