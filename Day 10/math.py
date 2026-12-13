import numpy as np

#Create a vector containing:

# vector = np.array([10, 20, 30, 40, 50])
# print("Vector: ",vector)
# print("Shape: ", vector.shape)
# print("Dimensions: ", vector.ndim)
# print("Data Type: ", vector.dtype)


#Vector operations

# A = np.array([10, 20, 30])
# B = np.array([5, 10, 15])
# print("Addition: ",A+B)
# print("Subtraction: ",A-B)
# print("Multiplication: ",A*B)
# print("Dot Product: ",np.dot(A,B))

#Matrix operations

# A = np.array([
#     [2, 4],
#     [6, 8]
# ])

# B = np.array([
#     [1, 3],
#     [5, 7]
# ])

# print("Addition: ", A+B)
# print("Multiplication: ", A*B)

# mat_mul = np.matmul(A,B)
# print("Matrix multiplication: ",mat_mul)
# print("Shape: ",mat_mul.shape)

#Statistical calculations

# marks = np.array([45, 55, 60, 70, 70, 80, 90, 95])
# print("Mean: ",np.mean(marks))
# print("Median: ",np.median(marks))
# print("Variance: ",np.var(marks))
# print("Standard Deviation: ",np.std(marks))
# print("Mean: ",np.mean(marks))

#Student performance analysis

students = np.array([
    [80, 75, 90],
    [60, 85, 70],
    [95, 90, 88]
])

# Calculate the average marks of each student.
print(np.mean(students, axis = 1))

# Calculate the average marks of each subject.
print(np.mean(students, axis = 0))

# Find the highest mark.
print(np.max(students))

# Find the lowest mark.
print(np.min(students))

# Find the overall average.
print(np.mean(students))

