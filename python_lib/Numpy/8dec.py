"""
l1= [1,2,3,4,5,6]

l2 = l1   # its assign operator use  so its create the view  and share the  memory.
l1[4] ="piyush"

print("l1 : ",l1)
print("l2 : ",l2)
# =======================================
l1= [1,2,3,4,5,6]

l2=l1.copy()  # copy  method  use  so its create the new memory.
l1[4] ="piyush"

print("l1 : ",l1)
print("l2 : ",l2)

# module  : 
    1. import  random  
    2. import dataetime 
    3. import  math 
    4. import  calender 
    
# lib : 
    1. numpy   : use  array  , matrix  mulplication 
    2. pandas  : data cleaning  
    3. matplotlib : basic graph
    4. seaborn    : stats analysis of  graph  
    
# terminal  : pip install numpy 

list  : 
    1. mutable  
    2. ordred 
    3. multiple data type   : int  str bool  complex  float
    4. store  : high  
    5. access : indexing 
ex : 
    names = ["ram","ravan" ,......."sita"]  ----->10000 
    
    print(names) 
    
    for  i in names :
        print(i)
numpy  : 
    1. fast 
    2. store : low 
    3. access : indexing
    4. hemogeneous  : same data type 
    5. mutable 
"""
import  numpy as np 

# create  array  : 
arr =np.array([1,2,3,4,5,6,7,8,9])  # 1d array  
print(arr)

# list  : 
"""
1 2 3 
4 5 6 
7 8 9

l1 = [[1,2,3], 
       [4,5,6], 
       [7,8,9] ]
       
print(l1[0][0])

"""
# 2 d array :
"""
arr1 =np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
print(arr1)
"""
# 3d array : 
"""
arr2 =np.array([
    [
        [1,2,3],
        [4,5,6]
    ]
])
print(arr2)
print(type(arr2))
"""
# ex :1 
"""
arr = np.array([1,2,3,4,5,6,7,8,9,23.90])
print(arr)
"""
# array attributes  : dtype  , ndim ,shape ,size  ,itemsize ,nbytes

arr2 =np.array(
    [
        [1,2],
        [4,5],
        [8,90]
    ]
)

print(arr2)
print(arr2.dtype)
print(arr2.ndim) # number  of  dimension  :1d 2d 3d 
print(arr2.shape) # number of row and column
print(arr2.size) # total number of elements
print(arr2.itemsize) # size of each element
print(arr2.nbytes) # total size of array

# 
arr3 = np.array([
    [1,23,4,67],
    [4,5,99,100],
    [7,8,9,34]
])
print(arr3.shape) # 4 row   3 col 