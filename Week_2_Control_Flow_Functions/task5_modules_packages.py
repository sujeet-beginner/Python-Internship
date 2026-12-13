
# Program to demonstrate Python built-in modules

import math
import random
import datetime

# Using math module
print("Math Module")

num = 25

print("Square root of", num, ":", math.sqrt(num))
print("Power of 5:", math.pow(5, 2))
print("Factorial of 5:", math.factorial(5))


# Using random module
print("\nRandom Module")

number = random.randint(1, 100)
print("Random number:", number)

fruits = ["Apple", "Banana", "Mango", "Orange"]
print("Random fruit:", random.choice(fruits))


# Using datetime module
print("\nDatetime Module")

current_date = datetime.datetime.now()

print("Current date and time:", current_date)
print("Formatted date:", current_date.strftime("%d-%m-%Y"))
print("Formatted time:", current_date.strftime("%H:%M:%S"))
