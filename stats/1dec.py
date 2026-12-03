"""
1 2 3     (0,0)1  (0,1)2  (0,2)3
4 5 6     (1,0)4  (1,1)5  (1,2)6
7 8 9     (2,0)7  (2,1)8  (2,2)9
          ------> 3 * 3  ----> matrix  
"""
import  pandas as pd 
import  matplotlib.pyplot as plt 
import seaborn as sns
import  numpy as np

"""
df =pd.read_csv("stats/sample_superstore.csv")

result = df.corr(numeric_only=True)

plt.figure(figsize=(10, 8))
sns.heatmap(result, 
            annot=True, 
            cmap="coolwarm", 
            center=0)
plt.title("Correlation Matrix")
plt.show()
"""

"""
scores = [72, 75, 68, 80, 74, 71, 78, 73] 
print(f"Mean: {np.mean(scores)}")
print(f"Median: {np.median(scores)}")
print(f"Variance: {np.var(scores)}")
print(f"Standard Deviation: {np.std(scores)}")

"""
"""
<p>Build a table named 'skew_table' with the mean, median, skewness from pandas `.skew()`, skewness from `scipy.stats.skew(x, bias=False)` and a shape label for each numeric column: 'Right skewed' above 0.5, 'Left skewed' below -0.5, otherwise 'Symmetrical'. Use `np.isclose` with `atol=0.001` to confirm the two skew values agree. Hint: pandas uses the bias-corrected formula, which is why `bias=False` is needed.</p>
2.
<p>Create a figure with 3 side-by-side `sns.histplot` charts (kde on) for the three columns, each with a solid vertical line at the mean and a dashed one at the median, and the skewness value in the title. Save it as 'skew_shapes.png' with `plt.savefig()` before `plt.show()`.</p>
3.
<p>Apply `np.log` to electricity_units, add a column electricity_log to the DataFrame, and build 'skew_fix_report.csv' with the skewness and the mean-minus-median gap for electricity_units and electricity_log. Check in code that the absolute skewness of electricity_log is below 0.5, then run Restart & Run All and submit the notebook.</p>
4.
<p>Generate 250 flats for a fictional housing society in a notebook named 'society_skew.ipynb', with flat_id, electricity_units (`np.random.lognormal(5.4, 0.5, 250)`), water_tank_pct (`np.clip(100 - np.random.exponential(12, 250), 0, 100)`) and lift_wait_seconds (normal, mean 45, standard deviation 8). Use `np.random.seed(42)` before generating and save the data as 'society_flats.csv'.</p>
"""


