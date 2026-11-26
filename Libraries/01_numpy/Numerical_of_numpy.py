import numpy as np
arr1 = np.array([15, 25, 35])
arr2 = np.array([5, 10, 15])

print(arr1 + arr2)
print(arr1 - arr2)

arr1 = np.array([20, 40, 60])
arr2 = np.array([2, 4, 5])

print(arr1 * arr2)
print(arr1 / arr2)

numbers = np.array([3, 4, 5, 6])

print(numbers ** 2)
print(numbers % 2)

numbers = np.array([9, 16, 25, 36, 49])

print(np.sqrt(numbers))
print(np.square(numbers))

numbers = np.array([-4, -2, 0, 2, 4])

print(np.abs(numbers))

numbers = np.array([1, 2, 3])

print(np.exp(numbers))

numbers = np.array([1, 2, 4, 10])

print(np.log(numbers))

arr1 = np.array([
    [10, 20],
    [30, 40],
    [50, 60]
])

arr2 = np.array([5, 10])

print(arr1 + arr2)

arr1 = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

arr2 = np.array([
    [5],
    [10]
])

print(arr1 + arr2)

marks= np.array([15, 25, 35, 45, 55])
print(np.sum(marks))

arr = np.array([
    [5, 10, 15],
    [20, 25, 30],
    [35, 40, 45]
])

print(np.sum(arr, axis=0))
print(np.sum(arr, axis=1))

marks = np.array([50, 60, 70, 80, 90])
print(np.mean(marks))

arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(np.mean(arr, axis=0))
print(np.mean(arr, axis=1))

numbers = np.array([15, 25, 35, 45, 55, 65, 75])

print(np.median(numbers))

numbers = np.array([10, 20, 30, 40, 50, 60])

print(np.median(numbers))

numbers = np.array([10, 10, 10, 10, 10])

print(np.var(numbers))

arr1 = np.array([10, 10, 10, 10, 10])

arr2 = np.array([5, 10, 15, 20, 25])

print(np.var(arr1))
print(np.var(arr2))

numbers = np.array([10, 20, 30, 40, 50])

print(np.std(numbers))

arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(np.std(arr, axis=0))
print(np.std(arr, axis=1))

marks = np.array([45, 12, 78, 23, 56, 9])

print(np.max(marks))
print(np.min(marks))

numbers = np.array([10, 20, 30, 40])

print(np.percentile(numbers, 25))

numbers = np.array([10, 20, 30, 40, 50])

print(np.percentile(numbers, 50))
print(np.quantile(numbers, 0.5))

numbers = np.array([10, 20, 30, 40])

print(np.cumsum(numbers))

study_hours = np.array([1, 2, 3, 4, 5])
stress = np.array([50, 40, 30, 20, 10])
print(np.cov(study_hours,stress))

arr1 = np.array([5, 10, 15])
arr2 = np.array([20, 25, 30])

result = np.concatenate((arr1, arr2))

print(result)
result = np.concatenate((arr1, arr2), axis=0)
print(result)

arr1 = np.array([[10, 20],
                 [30, 40]])

arr2 = np.array([[50, 60],
                 [70, 80]])

result = np.concatenate((arr1, arr2), axis=0)

print(result)

arr1 = np.array([10, 20, 30])
arr2 = np.array([40, 50, 60])

result = np.stack((arr1, arr2))

print(result)
print(result.shape)

result = np.stack((arr1, arr2), axis= 1)

print(result)
print(result.shape)

numbers = np.array([10, 20, 30, 40, 50, 60])

result = np.split(numbers, 3)

print(result)

numbers = np.random.randint(1,100,size = 50)

print(numbers)

numbers = np.random.randint(1, 51, size=10)

print(numbers)
numbers = np.random.rand(5)
print(numbers)

numbers = np.random.randn(5)
print(numbers)

numbers = np.array([5, 10, 15, 20, 25, 30])

result = np.random.choice(numbers, size=4 ,replace= False)

print(result)
np.random.seed(42)

numbers = np.random.randint(1, 100, size=5)

print(numbers)

numbers = np.array([5, 10, 15, 20, 25, 30])

np.random.shuffle(numbers)

print(numbers)

numbers = np.array([10, 20, 30, 40, 50])

result = np.random.permutation(numbers)

print("Original:", numbers)
print("Shuffled:", result)

arr1 = np.array([[2, 3],
                 [4, 5]])

arr2 = np.array([[1, 2],
                 [3, 4]])

result = np.matmul(arr1, arr2)

print(result)

arr1 = np.array([[2, 3],
                 [4, 5]])

arr2 = np.array([[1, 2],
                 [3, 4]])

result = np.dot(arr1, arr2)

print(result)

arr = np.array([[5, 10],
                [15, 20],
                [25, 30]])

result = np.transpose(arr)

print(result)

arr = np.array([[2, 3],
                [4, 5]])

result = np.linalg.det(arr)

print(result)

arr = np.array([[5, 6],
                [7, 8]])

result = np.linalg.inv(arr)

print(result)



arr = np.array([[2, 0],
                [0, 3]])

eigenvalues, eigenvectors = np.linalg.eig(arr)

print("Eigenvalues:")
print(eigenvalues)

print("Eigenvectors:")
print(eigenvectors)

arr = np.array([[4, 0],
                [0, 5]])

eigenvalues, eigenvectors = np.linalg.eig(arr)

print("Eigenvalues:")
print(eigenvalues)

print("Eigenvectors:")
print(eigenvectors)



numbers = np.array([10, 20, 30, 40, 50])

new_numbers = numbers.copy()

new_numbers[0] = 100

print("Original Array:", numbers)
print("Copied Array:", new_numbers)

numbers = np.array([10, 20, 30, 40, 50])

new_numbers = numbers.view()

new_numbers[0] = 100

print("Original Array:", numbers)
print("View Array:", new_numbers)

numbers = np.array([2, 4, 6, 8, 10])
result = numbers * 5
print(result)

import numpy as np
import time

numbers = np.arange(1, 1000000)

# Python loop
start = time.time()

result = []
for num in numbers:
    result.append(num * 2)

end = time.time()

print("Python Loop Time:", end - start)


# NumPy vectorization
start = time.time()

result = numbers * 2

end = time.time()

print("NumPy Time:", end - start)



import numpy as np

numbers = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

np.savetxt(
    r"D:\Data_science_with_AI\Libraries\01_numpy\output.csv",
    numbers,
    delimiter=",",
    fmt="%d"
)

print("CSV file saved successfully!")

