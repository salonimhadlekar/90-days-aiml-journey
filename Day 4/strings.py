#Reverse a string

name = "Python"
print(name[::-1])



#Check palindrome

user = input("Enter the name: ")
user = user.lower()

if user == user[::-1]:
    print("The name is a palindrome.")
else:
    print("The name is not a palindrome.")



#Count vowels and consonants

text = input("Enter a text: ")
text = text.lower()
vowels = "aeiou"
vowel_count = 0
consonant_count = 0

for char in text[:len(text)]:
    if char in vowels:
        vowel_count += 1
    elif char == " ":
        vowel_count
        consonant_count
    else:
        consonant_count += 1

print(f"Vowels: {vowel_count}, Consonants: {consonant_count}")
    


#Find the most frequent character

word = input("Enter a string: ")
frequency = {}

for i in word:
    if i in frequency:
        frequency[i] += 1
    else:
        frequency[i] = 1

max_char = max(frequency, key=frequency.get)
print("Most frequent character:", max_char)
print("Frequency:", frequency[max_char])



#Read a text file and count words

with open("sample.txt","r") as file:
    content = file.read()
words = content.split()
print(len(words))