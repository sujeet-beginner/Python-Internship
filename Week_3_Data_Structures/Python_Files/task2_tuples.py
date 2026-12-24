# Task 2: Tuples in Python

print("===== TUPLE OPERATIONS =====")

# Creating a tuple of course names
courses = ("Python", "Java", "SQL", "Web Development")

print("\nOriginal tuple:")
print(courses)


# Accessing tuple elements using indexing
print("\nAccessing tuple elements:")

print("First course:", courses[0])
print("Second course:", courses[1])
print("Last course:", courses[-1])


# Slicing a tuple
print("\nTuple slicing:")

print("Courses from index 1 to 2:", courses[1:3])
print("First two courses:", courses[:2])
print("Last two courses:", courses[-2:])


# Finding the length of a tuple
print("\nFinding the length of the tuple:")

print("Total number of courses:", len(courses))


# Joining two tuples (Concatenation)
print("\nTuple concatenation:")

more_courses = ("C++", "JavaScript")

all_courses = courses + more_courses

print("Additional courses:", more_courses)
print("Combined course list:", all_courses)


# Repeating tuple elements
print("\nTuple repetition:")

languages = ("Python", "Java")

repeated_languages = languages * 3

print("Original tuple:", languages)
print("Tuple repeated 3 times:", repeated_languages)


# Checking whether an element exists in a tuple
print("\nTuple membership testing:")

print("Is Python available?", "Python" in courses)
print("Is C available?", "C" in courses)


# Counting how many times an element appears
print("\nCounting tuple elements:")

language_names = ("Python", "Java", "Python", "C++", "Python")

print("Language tuple:", language_names)
print("Python appears:", language_names.count("Python"), "times")
print("Java appears:", language_names.count("Java"), "times")