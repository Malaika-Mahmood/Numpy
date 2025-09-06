import numpy as np
Array=np.array([2,3,4,5,6,7])
print(Array)

print("RESHAPING IN ARRAY")
#reshaping means change the dimension of array by data remains same.
#1D->2D , 2D->3D
print("From 1D TO 2D", Array.reshape(2,3))


print("FLATTENING IN NUMPY")

"""two funtions for converting multidimensisonal to 1D
    .ravel() returns view , change the original Array.
    .flatten() makes a copt , dont effect on original Array.
"""
arr=np.array([[5,10,15,20,25],[80,90,10,20,30]])
print("The original array is : ",arr)
print(".ravel() return the view",arr.ravel())

print(".flatten() returns the copy : ",arr.flatten())