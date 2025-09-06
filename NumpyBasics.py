import numpy as np
#to make 1 dimensional array in numpy.The Syntax is :
arr=np.array([10,20,30,40,50])
print("The 1D array :",arr)
#To make 2 dimensional in numpy . The syntax is:
array=np.array([[10,20,30],
               [40,50,60]])
print("the 2D array : ",array)
#To create zeros array in which there is all zeros , but in future we change the values of array.
print("The syntax of zeros array is :")
#np.zeros(shape) , shape shows the dimension of array
zero_arr=np.zeros(3)
print("1 value in shape represents that it is 1D array ",zero_arr)
#The 2 dimensional array is represented as
zero_Arr=np.zeros([2,3])
print("2 values in shape tells us its 2D array :",zero_Arr)
print("Ones Array , ALL VALUES ARE 1 IN ARRAY")
#np.ones(shape)
ones_Arr=np.ones(5)
print("it shows ones 1D array :",ones_Arr)
ones_arr=np.ones([2,2])
print("it shows the ones 2D array:",ones_arr)
print("TO MAKE ARRAY OF SPECIFIC NUMBER")
#np.full(shape,specific number)
specific_NumberArr=np.full(4,5)
print("The 1D array of specific number:",specific_NumberArr)
specific_2dArr=np.full([3,3],8)
print("The 2D array of specific Number :",specific_2dArr)
print("THE IDENTICAL MATRIX IN NUMPY")
#np.eye()
identical_Arr=np.eye(4)
print("the identical matrix that have 1 in diagnol and 0 at non-diagnol",identical_Arr)
print("SHAPE OF ARRAY")
#.shape attribute tells us about shape
print("First Number Represents the rows , 2nd number represents colounms.the shape of array is :",array.shape)
print("SIZE OF ARRAY")
#.size attribute tells us that how many elements are there in array
print("the size f array is :",arr.size)
print("DIMENSIONS OF ARRAY")
#.ndim attribute tells us about dimensions
print("1 represents the 1D Array :",arr.ndim)
print("2 represents the 2D Array :",array.ndim)
print("TYPE OF ARRAY")
#.dtype attribute tells us about the type of array
typeArr=np.array([1.2,2.2,3.3,4.4])
print("the type of array :",typeArr.dtype)
print("TO CHANGE THE TYPE OF ARRAY")
#.astye(new_type)
print("change the type of array:",typeArr.astype(int))



