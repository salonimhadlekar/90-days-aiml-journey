#Write a function that checks whether a given string is a palindrome.

def is_palindrome(s):
    s = s.lower()
    rev =""

    for i in range(len(s)-1,-1,-1):
        rev = rev + s[i]

    return s == rev

string = input("Enter a string: ")
print(is_palindrome(string))