import numpy as np
print("HANDLE MISSING VALUES IN NUMPY")

print("how to detect missing values in numpy?")
#np.nan means "not a number". np.isnan() detects these missing values , it gives output in boolean
#if the value is missing it gives true , otherwise false

array=np.array([10,20,np.nan,40,50,60,np.nan])
print("missing values gives true : ",np.isnan(array))

print("how to place missing values with number in numpy?")
#nan to num is method used to replace a missing value with number
#nan to num(arrayName, nan=value), by default value is 0
print("to replace with numbers",np.nan_to_num(array))
print("to replace with numbers",np.nan_to_num(array,nan=100))


print("How To Check Infinity Values IN NUMPY?")
arr = np.array([11, 23, np.inf, 33, -np.inf, -1])
print("Array:", arr)
print("Is Infinite?:", np.isinf(arr))

print("Replace infinity with positive and negative")
print(np.nan_to_num(arr,posinf=1000,neginf=-1000))
