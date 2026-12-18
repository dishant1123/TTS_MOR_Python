import numpy as np 

# stats functions in  numpy  : mean median   variance  std deviation 

"""
arr= np.array([10,28,-3,41,-55,66,72,18,19,-10])

print(arr.mean())  # 18.6 
print(np.median(arr)) # 14  18.5  
print(arr.var())   # 1246.44 
print(arr.std())  # 35.30
"""
# hstack vstack dstack : 
"""
arr= np.array([[10,28,-3,41,-55,66,72,18,19,-10]])

result = np.hstack(arr)
print("original  array : ",arr) 
print("hstack : ",result)
"""
# v stack : 
"""
arr= np.array([10,28,-3,41,-55,66,72,18,19,-10])

result = np.vstack(arr)
print("original  array : \n",arr) 
print("vstack : \n",result)
print(result.shape)
"""
# d stack : 
"""
arr =np.array([
    [
        [1,2,3], 
        [4,5,6],
        [7,8,9]
    ]])
result = np.dstack(arr)

print("original array : \n",arr)
print("d stack : \n",result )
print(result.shape)
"""
# flatten , ravel : convert any dementional array into 1D array. 

arr=np.array([
    [1,2,3],
    [4,5,6], 
    [7,8,9]
])
arr[2 :4] =900

flatten_array =arr.flatten()

print("original array : \n",arr)
print("flatten array : \n",flatten_array)

arr1=np.array([
    [1,2,3],
    [4,5,6], 
    [7,8,9]
])
arr[2:4]=900

ravel_array =arr1.ravel()
print("original array : \n",arr)
print("ravel array : \n",ravel_array)

# random.seed  -----> import  random  
