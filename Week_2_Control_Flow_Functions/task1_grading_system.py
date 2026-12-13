
# Student Grading System

marks = input("Enter your marks (0-100): ")

try:
    marks = float(marks)

    if marks < 0 or marks > 100:
        print("Invalid marks! Please enter marks between 0 and 100.")

    elif marks >= 90:
        print("Your Grade is A+")

    elif marks >= 80:
        print("Your Grade is A")

    elif marks >= 70:
        print("Your Grade is B")

    elif marks >= 60:
        print("Your Grade is C")

    elif marks >= 50:
        print("Your Grade is D")

    else:
        print("Sorry, you have Failed.")

except ValueError:
    print("Invalid input! Please enter numbers only.")
