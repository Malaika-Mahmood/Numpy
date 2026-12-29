import numpy as np
Arr1=np.array([10,20,30,40,50])
Arr2=np.array([60,70,80,90,100])
print("Array 1 is : ",Arr1)
print("Array 2 is :",Arr2)

print("STACKING IN ARRAYS")
#stacking means to hold data together in a vertical or horizontal way.
#vstack() stacks data vertically (as rows, one under the other).
#hstack() stacks data horizontally (side by side).
#vstack((Arr1,Arr2))

print("Array after stacking vertically : ",np.vstack((Arr1,Arr2)))
print("Array after stacking horizontally : ",np.hstack((Arr1,Arr2)))

print("SPLITTING IN ARRAYS")
#split to divide array into parts.
#split() needs equal parts, so 5 elements can not go into 2 parts with it.
#array_split() also allows parts of different size.
#vsplit() and hsplit() do the same for the rows and columns of 2D arrays.

split_arrays = np.array_split(Arr1, 2)

print("Original Array:", Arr1)
print("Split arrays are : ", split_arrays)
