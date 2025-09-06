import numpy as np
Array=np.array([5,10,15,20,25,30])
#To add Mathematical operations to numpy is very easy.
print("I want to add 2 in each element of array")
#      arrayName+specific number
print("To Add 2 in each elemnt :",Array+2)

print("TO SUBTRACT")
#   ArrayNmae-specific number , no need of loop
print("to subtract 1 from each element: ",Array-1)

print("FOR EXPONENT(POWER)")
#     ArrayName**specificNumber
print("To give the power of 2 to each elemnt",Array**2)

#Aggregation
print("AGGREGATION IN NUMPY")
#Aggregations means to summarize the dataset , what is mean , what is min value , max value , std, variance?
arr=np.array([100,2002,938,937,837,328,928,87238,872,1095,871,982,817,821,8723,637])

#.mean() is a method in numpy
print("Mean of array : ",arr.mean())

#max is a method to represent the maximum value in array
print("Maximum element in Array :",arr.max())

#min() is a metod in numpy to tell the minimum value in array
print("Minimum value in array :",arr.min())

#std() tells us about te standard deviation
print("Standard Deviation of Array :",arr.std())

#var() method tells us about the variance
print("Variance of array :",arr.var())

