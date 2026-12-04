#Your application should read a .txt file and analyze its content.

with open("sample.txt", "r") as file:
    content = file.read()

words = content.split()
total_words = len(words)

total_characters = len(content)

lines = content.splitlines()
total_lines = len(lines)

content = content.lower()
vowels = "aeiou"
vowel_count = 0 
consonant_count = 0

for char in content[0:]:
    if char.isalpha():
        if char in vowels:
            vowel_count += 1
        else:
            consonant_count += 1

frequency = {}
for char in content:
    if char.isalpha():
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] = 1
max_char = max(frequency, key=frequency.get)
max_frequency = frequency[max_char]

print("\n========== TEXT ANALYZER ==========")

print(f"Total Words: {total_words}")
print(f"Total Characters: {total_characters}")
print(f"Total Lines: {total_lines}")

print(f"Vowels: {vowel_count}")
print(f"Consonants: {consonant_count}")

print(f"Most Frequent Character: {max_char}")
print(f"Frequency: {max_frequency}")

print("===================================")
