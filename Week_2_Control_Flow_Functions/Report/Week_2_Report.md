
# Python Programming Internship
## Week 2 Assignment Report

### Topic: Control Flow & Functions

**Programming Language:** Python 3  
**Code Editor:** Visual Studio Code  
**Assignment:** Week 2

---

## Introduction

This assignment focuses on understanding control flow and functions in Python. It includes five practical tasks covering conditional statements, loops, functions, variable scope, and built-in modules.

The main objective is to improve my understanding of Python programming concepts through practical implementation.



---

## Task 1: Student Grading System

### Objective
To create a grading system using conditional statements such as if, elif, and else.

### Explanation
In this program, the user enters the student's marks. Based on the entered marks, the program displays the corresponding grade.

The program also checks for invalid marks and handles non-numeric inputs using try and except.

### Grade Criteria

| Marks | Grade |
|---|---|
| 90-100 | A+ |
| 80-89 | A |
| 70-79 | B |
| 60-69 | C |
| 50-59 | D |
| Below 50 | Fail |

### Sample Output

Enter your marks (0-100): 85

Your Grade is A

### Learning Outcome
Learned how to use conditional statements to make decisions in a Python program.


---

## Task 2: Loops and Number Patterns

### Objective
To understand the use of for and while loops in Python.

### Explanation
In this program, the user enters a positive integer.

A for loop is used to print numbers from 1 to N, while a while loop prints numbers from N to 1.

The program also uses a for loop to display the multiplication table of the entered number from 1 to 10.

### Sample Output

Enter a positive number: 5

Numbers from 1 to 5
1 2 3 4 5

Numbers from 5 to 1
5 4 3 2 1

Multiplication Table of 5

5 x 1 = 5
5 x 2 = 10
5 x 3 = 15
5 x 4 = 20
5 x 5 = 25
5 x 6 = 30
5 x 7 = 35
5 x 8 = 40
5 x 9 = 45
5 x 10 = 50

### Learning Outcome
Learned how to use for and while loops to repeat instructions and perform repetitive tasks in Python.


---

## Task 3: Calculator Using Functions

### Objective
To create a simple calculator using user-defined functions in Python.

### Explanation
In this program, separate functions are created to perform five arithmetic operations:

1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Modulus

The user enters two numbers and selects an operation. The corresponding function is called to calculate and display the result.

The program also handles division by zero and modulus by zero to avoid errors.

### Sample Output

Simple Calculator

1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Modulus

Enter first number: 20
Enter second number: 5
Enter your choice (1-5): 4

Result: 4.0

### Learning Outcome
Learned how to create and call user-defined functions and perform different arithmetic operations in Python.

---


---

## Task 4: Scope of Variables

### Objective
To understand the difference between local and global variables in Python.

### Explanation
In this program, a global variable named `x` is declared outside the functions with an initial value of 10.

Inside the first function, a local variable with the same name is created and assigned the value 20. This does not change the original global variable.

In the second function, the global keyword is used to modify the original global variable to 30.

This demonstrates how local and global variables work in Python.

### Sample Output

Before calling the function:
Global value of x: 10

Inside the function:
Local value of x: 20

After calling show_variable():
Global value of x: 10

Inside the second function:
Modified global value of x: 30

After changing the global variable:
Global value of x: 30

### Learning Outcome
Learned the difference between local and global variables and understood how the global keyword allows a function to modify a global variable.

---


---

## Task 5: Modules and Packages

### Objective
To understand and use Python's built-in modules such as math, random, and datetime.

### Explanation

In this program, three built-in Python modules are imported and used.

**1. Math Module**

The math module is used to perform mathematical calculations.

- `math.sqrt()` calculates the square root.
- `math.pow()` calculates the power of a number.
- `math.factorial()` calculates the factorial of a number.

**2. Random Module**

The random module is used to generate random values.

- `random.randint()` generates a random integer.
- `random.choice()` selects a random item from a list.

**3. Datetime Module**

The datetime module is used to work with dates and times.

- `datetime.now()` displays the current date and time.
- `strftime()` formats the date and time into a readable format.

### Sample Output

Math Module

Square root of 25 : 5.0  
Power of 5: 25.0  
Factorial of 5: 120

Random Module

Random number: 47  
Random fruit: Mango

Datetime Module

Current date and time: (Your current date and time)  
Formatted date: 14-12-2026  
Formatted time: (Your current time)

Note: Random values and date/time will vary when the program runs.

### Learning Outcome

Learned how to import and use Python's built-in modules for mathematical calculations, random number generation, random selection, and date/time operations.

---


---

## Overall Conclusion

Through this Week 2 assignment, I gained practical knowledge of important Python programming concepts.

I learned how to use conditional statements to make decisions, loops to perform repetitive tasks, and functions to organize reusable code.

I also understood the difference between local and global variables and learned how to use Python's built-in modules such as math, random, and datetime.

Overall, this assignment helped me improve my programming skills and understand how Python concepts are used in practical applications.

---

**End of Week 2 Assignment Report**
