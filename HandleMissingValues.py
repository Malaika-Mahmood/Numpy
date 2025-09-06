import numpy as np
print("HANDLE MIISING VALUES IN NUMPY")

print("how to detect missing values in numpy?")
#np.nan() is a method used to detect missing values , it is not a number , it gives output in boolean
#if the value is misisng it gives true , otherwise false

array=np.array([10,20,np.nan,40,50,60,np.nan])
print("missing values gives true : ",np.isnan(array))

print("how to place missing values with number in numpy?")
#nan to num is method used to replace a missing value with number
#nan to num(arrayName, nan=value), by default value is 0
print("to replace with nmbers",np.nan_to_num(array))
print("to replace with nmbers",np.nan_to_num(array,nan=100))


print("How To Check Infinity Values IN NUMPY?")
arr = np.array([11, 23, np.inf, 33, -np.inf, -1])
print("Array:", arr)
print("Is Infinite?:", np.isinf(arr))

print("Replace infinity with posotive and negative")
print(np.nan_to_num(arr,posinf=1000,neginf=-1000))
