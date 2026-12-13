
# Program to demonstrate variable scope

# Global variable
x = 10


def show_variable():
    # Local variable with the same name
    x = 20

    print("Inside the function:")
    print("Local value of x:", x)


def change_global():
    global x
    x = 30

    print("\nInside the second function:")
    print("Modified global value of x:", x)


print("Before calling the function:")
print("Global value of x:", x)

show_variable()

print("\nAfter calling show_variable():")
print("Global value of x:", x)

change_global()

print("\nAfter changing the global variable:")
print("Global value of x:", x)
