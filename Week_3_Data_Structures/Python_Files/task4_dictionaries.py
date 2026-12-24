# Task 4: Dictionaries in Python

print("===== STUDENT INFORMATION DICTIONARY =====")

# Creating a dictionary with student information
student = {
    "Name": "Aarav",
    "Age": 21,
    "Course": "Python",
    "City": "Pune"
}

print("\nOriginal student information:")
print(student)


# Accessing dictionary values
print("\nAccessing student information:")

print("Student Name:", student["Name"])
print("Student Age:", student["Age"])
print("Student Course:", student["Course"])
print("Student City:", student["City"])


# Adding new information to the dictionary
print("\nAdding new information:")

student["Email"] = "aarav@gmail.com"
student["Phone"] = "9876543210"

print("Updated student information:", student)


# Updating existing student information
print("\nUpdating student information:")

student["Age"] = 22
student["City"] = "Mumbai"

print("Updated student age:", student["Age"])
print("Updated student city:", student["City"])
print("Updated student information:", student)


# Removing information from the dictionary
print("\nRemoving student information:")

student.pop("Phone")
print("After removing phone number:", student)

del student["Email"]
print("After removing email:", student)


# Displaying all dictionary keys and values
print("\nDisplaying dictionary keys and values:")

print("All keys:", student.keys())

print("All values:", student.values())

print("All key-value pairs:", student.items())


# Displaying student details using a for loop
print("\nFinal student details:")

for key, value in student.items():
    print(key, ":", value)

print("\n===== END OF TASK 4 =====")