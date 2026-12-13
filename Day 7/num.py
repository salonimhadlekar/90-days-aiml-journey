import numpy as np

numbers = np.random.randint(1, 100, size=5)
print(numbers)

number = np.random.rand(5)
print(number)

num = np.random.randn(5)
print(num)

rng = np.random.default_rng(seed=42)
numbers = rng.integers(1, 100, size=5)
print(numbers)


#Calculate the average of each row in a matrix.
marks = np.array([
    [80, 90, 70],
    [85, 95, 75],
    [60, 80, 90]
])

print("Average of each row: ", np.mean(marks, axis = 1))


#Generate 20 random integers between 1 and 100.
random_int = np.random.randint(1, 100, size = 20)
print(random_int)


#Calculate the dot product of two vectors.
A = np.array([1, 2, 3])
B = np.array([4, 5, 6])

dot_product = np.dot(A,B)
print(dot_product)


#Implement cosine similarity.
A = np.array([1, 0])
B = np.array([0, 1])

dot_product = np.dot(A,B)

magn_A = np.linalg.norm(A)
magn_B = np.linalg.norm(B)

cosine_simil = dot_product/(magn_A * magn_B)
print(cosine_simil)


#Create two matrices and multiply them.
Mat_1 = np.array([
    [1, 2],
    [3, 4]
])

Mat_2 = np.array([
    [5, 6],
    [7, 8]
])

product = np.dot(Mat_1, Mat_2)
print(product)


A = np.array([1, 2, 3])
B = np.array([4, 5, 6])

result = np.dot(A, B)

print(result)