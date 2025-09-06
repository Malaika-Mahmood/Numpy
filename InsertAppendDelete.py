import numpy as np
rray=np.array([1,2,3,4,5,6,7,8])
print("the array :",rray)
print("INSERTING IN ARRAYS")
#insert() method is to add elements to specific index in array
#insert(arr_name,index,value,axis),axis0 means row , axis1 means colounm
print("to insert element in array at specific index")
Array1=np.insert(rray,3,20,axis=0)
print(Array1)

print("APPEND IN ARRAYS")
#append() is used to add elements in the end of array.
#np.append(arr_name,value)
print("the original array : ",rray)
Array2=np.append(rray,30)
print("to add elemt in the end",Array2)

print("APPEND IN 2D ARRAYS")
Array=np.array([[10,20,30],[40,50,60]])
#to insert colounm at index 1
array3=np.insert(Array,1,[80,90],axis=1)
print("to insert colounm at index",array3)

print("REMOVING ELEMENTS IN ARRAYS")
#delete() remove the element form specific index.
#delete(arr_name, index)
print(array3)
print("To remove element")
aarr=np.delete(array3,1,axis=0)
print(aarr)

print("TO CONCATENATE ARRAYS")
r1=np.array([77,88,99,66])
r2=np.array([11,22,33,44,55])
r3=np.concatenate((r1,r2))
print(r3)