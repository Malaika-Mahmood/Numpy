import numpy as np

print("BroadCasting In NUmpy")
#in broadcasting , there is no need of loop . the mathemeatical operation on array done very fast with the help of broadcasting and there is no need of loops.
array=np.array([10,20,30,40])
result=array*2 #sing expanded element multiply itself with every array element
print(result)

#if the dimensions of array same , it will o through braodcasting easily.
Array=np.array([[11,12,13,14],
                [11,22,33,44]])
Array1=np.array([5,10,15,20])
output=Array+Array1
print(output)

