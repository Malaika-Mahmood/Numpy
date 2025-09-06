import numpy as np
Arr1=np.array([10,20,30,40,50])
Arr2=np.array([60,70,80,90,100])
print("Array 1 is : ",Arr1)
print("Array 2 is :",Arr2)

print("STCKING IN ARRAYS")
#stacking means to hold data together in a vertical or horizontal way.
#vstack() means to stack data horizontally.
#hstack() means to stack data vertically
#vstack((Arr1,Arr2))

print("Array after stacking horizontally : ",np.vstack((Arr1,Arr2)))
print("Array after stacking vertically : ",np.hstack((Arr1,Arr2)))

print("SPLITTING IN ARRAYS")
#split to divide array into parts.
#vsplit( and hsplit()

split_arrays = np.split(Arr1, 2)

print("Original Array:", Arr1)
print("Splitted arrays are : ", split_arrays)
