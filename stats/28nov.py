"""Business problem:

A company claims that its average daily revenue is ₹50,000. We collect revenue data for 10 days and want to check whether the actual average revenue is significantly different from ₹50,000.

Day	Revenue (₹)
1	48000
2	52000
3	51000
4	49000
5	53000
6	55000
7	47000
8	52000
9	54000
10	51000

import pandas as pd 
from scipy import  stats.tt_test_1samp 

step :1  create the data set  

	df = pd.Dataframe({
	"revenue" :[48,52 ......51] 	
})
step :2  calculate the mean 
	
	mean_of_revenue = df['revenue'].mean()  /  np.mean(revenue)
	print("mean of  revenue is  : ",mean_of_revenue)
	population_mean =50000 

step :3  perform the one sample t_test : stats.tt_test_1samp  

	pvalue,tt_test = stats.tt_test_1samp(revenue , population_mean)

step :4  result  
	print(pvalue)
	print(tt_test)
step :5  Hypothesis decision  
	
	if pvalue <= 0.05 : 
		print() 
	else :
		print()	
"""

import  pandas as pd 
from scipy.stats import ttest_1samp

df = pd.DataFrame(
   {
       "revenue" : [48000,52000,51000,49000,53000,55000,47000,52000,54000,51000]
   } 
)
print(df)
