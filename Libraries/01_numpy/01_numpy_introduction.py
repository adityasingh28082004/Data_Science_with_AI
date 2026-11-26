import numpy as np
marks = np.array([80, 75, 90, 65, 85])
print (marks)
print(type(marks))
array = np.array([100 , 200 ,300,400,500])
print(array)
print(type(array))

marks = np.array([[40,50,60,70],[80,90,100,110]])
print(marks)
print(type(marks))

array1 = np.array([1,2,4,5])
array2 = np.array([[2,4,5,6,] , [4,9,8,7]])

print(array1.ndim)
print(array2.ndim)
array2 = np.array([[2,4,5,6,] , [4,9,8,7]])
print(array2.shape)

age = np.array([20, 25, 30, 35])

salary = np.array([25000.5, 30000.5, 40000.5])

result = np.array([True, False, True])

print(age.dtype)
print(salary.dtype)
print(result.dtype)

numbers = np.array ([10,20,30,40,50 ],dtype= np.float32)
print(numbers)
print(numbers.dtype)
numbers = np.array([100,200,300,400,500])
new_numbers= numbers.astype(np.float64)

print(new_numbers)
print(new_numbers.dtype)
numbers = np.zeros(6)
print(numbers)
numbers= np.ones(5)
print(numbers)
numbers = np.arange(2,21,2)
print(numbers)

numbers = np.zeros((3,4))
print(numbers)
numbers= np.ones((2,3))
print(numbers)

numbers = np.full((3,3),25)
print(numbers)

numbers = np.array([10, 20, 30, 40, 50, 60])
print(numbers.reshape(3,2))

numbers = np.array([
    [5, 10, 15],
    [20, 25, 30]
])

print(numbers.T)

numbers = np.array([
    [5, 10, 15],
    [20, 25, 30]
])

print(np.sum(numbers, axis=0))
print(np.sum(numbers, axis=1))

