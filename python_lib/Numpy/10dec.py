import numpy as np  
"""
arr =np.arange(1,10)
arr=np.arange(1,10,2)
arr=np.arange(-10,10,2)
arr=np.arange(10,-10,-2)
print(arr)
"""

import  random 

"""
arr =np.random.random(10)  #  0 -1 --->1 exclude 
arr =np.random.randint(low =-10,high=10,size =5)  #  0 -1 --->1 exclude 
arr =np.random.choice(['mital','praincy','anam',"jeet",'vishnu'],size =3)
print(arr)
"""
# reshape : 
"""
arr=np.arange(1,10).reshape(9,1)
arr=np.arange(1,30,2).reshape(5,3)
arr=np.arange(1,33).reshape(2,4,4)
arr=np.arange(1,33).reshape(2,2,2,4)
print(arr) 
"""

# zero , ones , eye  ,identity 
# arr =np.zeros(10,dtype=int).reshape(5,2)
# arr =np.ones(10,dtype=int).reshape(5,2)

# arr1=np.array([
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ])

# arr =np.zeros_like(arr1)   #---> convert whole  array  with zero .
# arr =np.ones_like(arr1)#---> convert whole  array  with one .
# print(arr)

# arr =np.eye(5) # identity matrix 
arr = np.identity(5) # identity matrix
print(arr)

"""
ex : 

1 2 3      (0,0)1  (0,1)2  (0,2) 
4 5 6      (1,0)4  (1,1)5  (1,2)6
7 8 9      (2,0)7  (2,1)8  (2,2)9

"""
