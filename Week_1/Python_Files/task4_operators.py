
# Task 4: Operators in Python
# Simple Calculator

# Taking two numbers from the user
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Performing mathematical operations

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
modulus = num1 % num2
exponent = num1 ** num2

# Displaying the results

print("\n----- Calculator Results -----")

print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)

# Checking division by zero
if num2 != 0:
    division = num1 / num2
    print("Division:", division)
    print("Modulus:", modulus)
else:
    print("Division: Cannot divide by zero")
    print("Modulus: Cannot calculate modulus by zero")

print("Exponent:", exponent)
