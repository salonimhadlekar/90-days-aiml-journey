#1. Remove duplicates from a list

order = [1, 2, 2, 3, 4, 4, 5]

unique = []

for i in order:
    if i not in unique:
        unique.append(i)

print(unique)



#2. Count word frequency using dictionaries

words = ["apple", "banana", "apple", "orange", "banana", "apple"]
word_freq = {x : words.count(x) for x in words}

print(word_freq)



#3. Find common elements between two lists

a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]

common = []
for i in a:
    if i in b:
        common.append(i)

print(common)


#4. Sort a list

numbers = [45, 12, 89, 23, 5, 67]
#numbers.sort()
print(sorted(numbers))
print(numbers)


#5. Find the second-highest number

number = [10, 50, 30, 50, 40]
number = list(set(number))
number.sort()

print(number[-2])


#6. Find the sum of all elements in a list.

order = [1, 2, 2, 3, 4, 4, 5]
sum = 0

for i in order:
    sum += i
print(sum)

#7. Count how many even and odd numbers are present in a list.

num = [1, 2, 3, 4, 5, 6, 7, 8]
count_even = 0
count_odd = 0

for i in num:
    if i % 2 ==0:
        count_even += 1
    else:
        count_odd += 1

print("Even numbers count:", count_even)
print("Odd numbers count:", count_odd)


#8. Create a dictionary containing student names and marks, then print students scoring above 75.

student = {"Saloni":95, "Anuja":90, "Pratiksha":65, "Dhruvi":70}

for key, value in student.items():
    if value > 75:
        print(key,":",value)

#9. Find the maximum and minimum elements without using max() or min().

elements = [45, 12, 89, 23, 5, 67]
max = elements[0]
min = elements[0]

for i in elements:
    if i > max:
        max = i
    if i < min:
        min = i

print("Maximum:", max)
print("Minimum:", min)


#10. Given a list of names, create a new list containing only names longer than five characters using list comprehension.

names = ["Alice", "Bob", "Charlie", "David", "Eve"]
long_name = [x for x in names if len(x) > 4]
print(long_name)