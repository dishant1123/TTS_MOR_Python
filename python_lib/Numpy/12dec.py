import numpy  as np 
"""arr = np.array([
    [
        [1,2,3], 
        [4,5,6] 
    ]
])

print(arr) 
print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)
"""

# slicing  : 
"""
index start  number  : 0 
positive  index number  : direction  : l  to  r 
negative  index number  : direction  : r  to  l    ----> start  with -1 
"""
"""
arr = np.array([12,34,56,78,90,134,67,89,22,560])
print(arr)
print(arr.shape)
print(arr[0:5])
print(arr[2: 10 :2])
print(arr[-9 : -1])
print(arr[-2 :-8 :-1])
print(arr[ : :-2])
"""
#  -8 -7 -6 -5 -4 -3 -2 -1 0  1 2 3 4 5 6 7 8 9 

arr=np.array([
    [1,2,3,4,5],
    [6,7,8,9,10],
    [11,12,13,14,15],
    [16,17,18,19,20],
    [21,22,23,24,25],
    [26,27,28,29,30]
])
'''
1 2 3 4 5    --------> 0
6 7 8 9 10   --------> 1
11 12 13 14 15 --------> 2
16 17 18 19 20 --------> 3
21 22 23 24 25 --------> 4
26 27 28 29 30 --------> 5
'''
print(arr)
print(arr[0])
print(arr[0][0])
print(arr[2:5])
print(arr[:,2:4])
print(arr[2:5,2:4])
print(arr[1:5:2 ,-2 : -6 :-2 ])