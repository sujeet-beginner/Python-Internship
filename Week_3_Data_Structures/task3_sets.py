# Task 3: Sets in Python

print("===== SET OPERATIONS =====")

# Creating a set of student names
students = {"Aarav", "Riya", "Kabir", "Meera"}

print("\nOriginal set of students:")
print(students)


# Removing duplicate values from a list
print("\nRemoving duplicates using a set:")

numbers = [10, 20, 10, 30, 20, 40, 10]

print("Original list:", numbers)

unique_numbers = set(numbers)

print("After removing duplicates:", unique_numbers)


# Adding elements to a set
print("\nAdding elements to the set:")

students.add("Ishaan")
students.add("Anaya")

print("Updated student set:", students)


# Removing elements from a set
print("\nRemoving elements from the set:")

students.remove("Riya")
print("After using remove():", students)

students.discard("Kabir")
print("After using discard():", students)


# Performing union operation
print("\nSet union operation:")

python_students = {"Aarav", "Riya", "Kabir"}
java_students = {"Riya", "Meera", "Ishaan"}

all_students = python_students.union(java_students)

print("Python students:", python_students)
print("Java students:", java_students)
print("Students in both groups:", all_students)


# Performing intersection operation
print("\nSet intersection operation:")

common_students = python_students.intersection(java_students)

print("Students attending both courses:", common_students)


# Performing difference operation
print("\nSet difference operation:")

python_only = python_students.difference(java_students)
java_only = java_students.difference(python_students)

print("Students only in Python:", python_only)
print("Students only in Java:", java_only)