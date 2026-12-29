import numpy as np
theArray=np.array([10,11,12,13,14,15,16,17,18,19,20])
print("INDEXING IN ARRAY")
#Indexing is used to pick one element from array , numpy has a "zero index concept".
#array[index] for 1D
print("To select the value by index:",theArray[3])
#array[rows,columns] for 2D
print("SLICING IN NUMPY")
#to select multiple elements in array.
#array[start,stop,step], from where you want to start and to end , step means how many elements to move each time.
print(theArray[2:5])
print(theArray[::2]) #access every second element
#to reverse the array
print("to reverse the array",theArray[::-1])

print("FANCY INDEXING IN NUMPY")
#it helps when you want to select non sequential elements.
print(theArray[[2,7,4,1,6]])


print("BOOLEAN MASKING IN NUMPY")
#to select elements from Array based on condition.
#[condition] print(arr[arr>2])
print("Based On Conditions : ",theArray[theArray>15])
