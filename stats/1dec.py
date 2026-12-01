"""
1 2 3     (0,0)1  (0,1)2  (0,2)3
4 5 6     (1,0)4  (1,1)5  (1,2)6
7 8 9     (2,0)7  (2,1)8  (2,2)9
          ------> 3 * 3  ----> matrix  
"""
import  pandas as pd 
import  matplotlib.pyplot as plt 
import seaborn as sns

df =pd.read_csv("stats/sample_superstore.csv")

result = df.corr(numeric_only=True)

plt.figure(figsize=(10, 8))
sns.heatmap(result, 
            annot=True, 
            cmap="coolwarm", 
            center=0)
plt.title("Correlation Matrix")
plt.show()
