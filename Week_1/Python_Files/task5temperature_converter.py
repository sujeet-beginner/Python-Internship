
# Task 5: Temperature Converter
# Mini Python Project

print("===== TEMPERATURE CONVERTER =====")

print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

# Taking user's choice
choice = int(input("Enter your choice (1 or 2): "))

# Converting Celsius to Fahrenheit
if choice == 1:

    celsius = float(input("Enter temperature in Celsius: "))

    fahrenheit = (celsius * 9/5) + 32

    print("\n----- Conversion Result -----")
    print(f"{celsius} Celsius = {fahrenheit:.2f} Fahrenheit")

# Converting Fahrenheit to Celsius
elif choice == 2:

    fahrenheit = float(input("Enter temperature in Fahrenheit: "))

    celsius = (fahrenheit - 32) * 5/9

    print("\n----- Conversion Result -----")
    print(f"{fahrenheit} Fahrenheit = {celsius:.2f} Celsius")

# Handling invalid choices
else:
    print("Invalid choice! Please select 1 or 2.")

print("\nThank you for using the Temperature Converter!")
