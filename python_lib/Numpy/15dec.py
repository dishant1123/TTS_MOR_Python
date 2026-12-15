import  numpy as np  

# sum  min max  argmin argmax  sort  argsort  

"""arr=np.array([
    [-1,2,-9],
    [5,6,-8],
    [7,8,9] 
])
print(arr) 
print(arr.sum())
print(arr.sum(axis=0))   
print(arr.sum(axis=1))  

print(arr.min())#-9
print(arr.min(axis=0)) # [-1 ,2 ,-9]
print(arr.min(axis=1))  #[-9,-8,7]

print(arr.max())  # 9
print(arr.max(axis=0))
print(arr.max(axis=1))

# arg min : return index number of min value  

print(arr.argmin()) # 
print(arr.argmin(axis=0)) 
print(arr.argmin(axis=1)) 

print(arr.argmax()) # 8
print(arr.argmax(axis=0)) #[ 0 1 2 ]
print(arr.argmax(axis=1)) #[1 1 2]

"""

arr =np.array([
    [1,2,3],
    [4,5,6],
    [7,8,9]
])
arr[2:4,2:4] =900 
print(arr)

# task  : 

"""
task :1 Get the following array using intrinsic methods and slicing: using np.ones +slicing 

1 1 1 1 1
1 0 0 0 1
1 0 9 0 1
1 0 0 0 1
1 1 1 1 1 

np.ones((5,5)) ---->   

task :2 array shown below using advanced indexing : using  np.arange + slicing 

1 2 3 4 5
6 7 8 9 10
11 12 13 14 15
16 17 18 19 20
21 22 23 24 25
26 27 28 29 30	

output  : [[11,12],
	   [16,17]]

task :3 using  np.arange()  create the array  (5,6)
input  : 
1 2 3 4 5
6 7 8 9 10
11 12 13 14 15
16 17 18 19 20
21 22 23 24 25
26 27 28 29 30	

output  :[[2,8,14,20]] 

task :4  using  np.arange()  create the array  (6,5)
1 2 3 4 5
6 7 8 9 10
11 12 13 14 15
16 17 18 19 20
21 22 23 24 25
26 27 28 29 30	

output : [[4,5],
	  [24,25],
	  [29,30]]
	

"""