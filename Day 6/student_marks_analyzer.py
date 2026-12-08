import numpy as np

marks = np.array([78, 85, 92, 67, 99])

# Calculate average
print("Average: ",np.mean(marks))

# Find highest and lowest
print("Highest marks: ",np.max(marks))
print("Lowest marks: ",np.min(marks))

# Calculate median and standard deviation
print("Median: ",np.median(marks))
print("Standard Deviation: ",np.std(marks))

# Students scoring above 80
print("Above 80: ",marks[marks > 80])

# Add bonus marks
upd_marks = marks + 5

# Ensure marks never exceed 100
upd_marks[upd_marks > 100] = 100
print("Updated marks: ",upd_marks)

# Count students who passed (40 or above)
passed = np.sum(marks >= 40)
print("Number of students passed: ",passed)