# Task 1: Lists in Python

print("===== LIST OPERATIONS =====")

# Creating a list of student names
students = ["Aarav", "Riya", "Kabir", "Meera"]

print("\nOriginal list of students:")
print(students)


# Accessing elements using indexing

print("\nAccessing list elements:")

print("First student:", students[0])
print("Second student:", students[1])
print("Last student:", students[-1])


# Adding elements to the list

print("\nAdding elements to the list:")

# Adding a student at the end
students.append("Ishaan")

# Adding a student at index 1
students.insert(1, "Anaya")

print("Updated student list:", students)


# Updating an element in the list

print("\nUpdating an element:")

# Changing the student name at index 2
students[2] = "Karan"

print("Updated student list:", students)


# Removing elements from the list

print("\nRemoving elements from the list:")

# Removing Karan from the list
students.remove("Karan")

# Removing the last student
removed_student = students.pop()

print("Student list after removing elements:", students)
print("Student removed using pop():", removed_student)


# Sorting the list

print("\nSorting the student list:")

# Arranging student names alphabetically
students.sort()

print("Sorted student list:", students)