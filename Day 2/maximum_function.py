#Write a function that accepts three numbers and returns the maximum.

def max_of_three(a,b,c):
    if a >= b and a >= c:
        return a

    elif b >= a and b >= c:
        return b

    else:
        return c


result = max_of_three(10,100,40)
print(result)

