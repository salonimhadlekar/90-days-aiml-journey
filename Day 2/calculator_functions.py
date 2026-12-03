#Create separate functions for addition, subtraction, multiplication and division.

def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = input("Enter operation (+, -, *, /): ")

if c=='+':
    print(add(a,b))
elif c=='-':
    print(sub(a,b))
elif c=='*':
    print(mul(a,b))
elif c=='/':
    print(div(a,b))
else:
    print("Invalid operation.")