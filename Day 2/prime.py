#Determine whether a number is prime or not.

n = int(input("Enter a number: "))

if n <= 1:
    print("It is not prime number")

else:

    for i in range(2,n):
        if n % i == 0:
            print("It is not prime number")
            break

    else:
        print("It is a prime number")