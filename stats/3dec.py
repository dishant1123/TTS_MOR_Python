"""Business scenario:

An e-commerce company sells four different products: Laptop, Mobile, Tablet, and Headphones.

The company wants to check whether customers prefer all four products equally.

===============================================================================

from scipy.stats import chisquaretest
# Step 1: Create dataset
data = {
    'Product': ['Laptop', 'Mobile', 'Tablet', 'Headphones'],
    'Observed': [40, 30, 20, 10]
}
df = pd.dataframe(data)
print(df) 

# Step 2: Calculate expected frequency : sum  : total = df['obs'].sum() 
					calculate the  expected   :   (total /4) * 4  =100 

# Step 3: Apply Chi-Square test : apply the  chi square test  ----> give the two arg  for  obs and  expected 

p_value , chi_test = chisquaretest(f_obs , f_expe 
					) 


# Step 4: Display results
	print(p_value)
 
# Step 5: Conclusion : taken alpha  value  : 0.05     p_value < 0.05    ------>   h1 

=============================================================================
Example 2: Chi-Square Test of Independence
Business scenario: Gender vs Product Preference

An e-commerce company wants to understand whether gender influences product preference.

Gender	Laptop	Mobile	Tablet
Male	40	30	20
Female	20	40	50
Total	60	70	70

 Hypotheses:
- H0: Gender and product preference are independent (no significant relationship).
- H1: Gender and product preference are associated (significant relationship).

same  step follow and only changes in  the   chi2_contingency  -----> from scipy.stats import chi2_contigency

	chi_stat, p_value, dof, expected = chi2_contingency()

============================================================================
ANNOVA  : 

Dataset
Customer	Young	Middle	Senior
1		200	400	600
2		220	420	620
3		250	450	650
4		230	430	630
5		210	410	610
6		240	440	640
7		260	460	660
8		280	480	680
9		270	470	670
10		250	450	650


1. creat the dataframe 
2. calculate the  all column mean  : df['young'].mean() , df['middle'].mean() , df['senior'].mean()
3. apply  one way anova  :from scipy.stats import f_oneway
	
4. decision  :taken alpha value  :0.05 
5. graph  : box plot  , bar plot 

important : 

1. mean midean  mode   -----> coeff variance   ----> std ,variance 
2. byes therom 
3. CLT 
4. regression  analysis : using pandas method  : df.corr()  and  graph  using  sns.heatmap() 
5. hypothesis testing : chi , anova  


"""
import  pandas as pd 
import  numpy as np 
from scipy.stats import f_oneway 
 
 