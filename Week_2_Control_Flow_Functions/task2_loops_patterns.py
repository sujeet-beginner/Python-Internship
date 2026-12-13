
# Program to demonstrate loops in Python

n = int(input("Enter a positive number: "))

if n <= 0:
    print("Please enter a number greater than 0.")

else:
    # Printing numbers from 1 to N using for loop
    print("\nNumbers from 1 to", n)

    for i in range(1, n + 1):
        print(i, end=" ")

    # Printing numbers from N to 1 using while loop
    print("\n\nNumbers from", n, "to 1")

    i = n
    while i >= 1:
        print(i, end=" ")
        i -= 1

    # Printing multiplication table
    print("\n\nMultiplication Table of", n)

    for i in range(1, 11):
        print(n, "x", i, "=", n * i)
