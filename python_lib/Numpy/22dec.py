import  numpy  as np  
import  random 

# append ,unique  , delete ,insert 

"""
arr= np.array([12,1,33,44,-5,67,17,78,39,10,10,10])
print(arr)
print(np.append(arr,100))   # add element in last 
print(np.insert(arr,1,1000))  # add element in index 1 
print(np.delete(arr,4))  # delete element in index 4
print(np.unique(arr))  # remove duplicate element sorted unique elements of an array.
"""

# spilt ,array_split  : 

"""
arr= np.array([12,1,33,44,-5,67,17,78,39,10])

print(np.split(arr,2))  # split array into 2 equal parts
print(np.split(arr,3))
print(np.array_split(arr,3))
"""

# concatenate : 
"""
arr=np.array([1,2,3,4,5])
arr1=np.array([6,7,8,9,10])

arr=np.array([[1,2,3,4,5],
              [6,7,8,9,10]])
arr1=np.array([[11,12,13,14,15],
               [16,17,18,19,20]])

print(np.concatenate((arr,arr1)))
"""

# view ,copy : 
"""
arr=np.array([1,2,3,4,5])
arr1 =arr.view()
arr[2] =23
print("original array : ",arr)
print("view",arr1)
"""

"""
arr=np.array([1,2,3,4,5])
arr1 =arr.copy()
arr[2] =23
print("original array : ",arr)
print("copy",arr1)
"""
# where : condition ---->return index  of array  

"""arr=np.array([10,20,30,40,50])
print(np.where(arr>20))
"""

np.random.seed(40)
arr =np.random.randint(low=-10,high=10,size=(3,4))

print(arr)
