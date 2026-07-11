#numpy:
import numpy as np
import time

# lst = list(range(10000000))
# # 1,100000 - 1+2+3+4+5+6+7+8+9+10.............100000

# arr = np.arange(1_000_000, dtype=np.int64)
# # arr = np.arange(10000000)

# #This calculation is with list
# start = time.time()
# print(start)
# print(f' sum of all elements in a given is is : {sum(lst)}')
# print(f'processing time by list : {time.time() - start}')

# #Time processing by numpy array
# start = time.time()
# print(start)
# print(f' sum of all elements in a given numpy array is : {np.sum(arr)}')
# print(f'processing time by numpy array is : {time.time() - start}')
# print(time.time())

#define a 2d array
image = np.array([[2,3,6,1],[3,4,0,0]])
# result = np.multiply(image,6)
# print(result)
image2 = np.array([[4,5,2,3],[6,7,4,6]])
result2 = np.multiply(image,image2)
print(image)
result3 = image+image2
print(result3)
