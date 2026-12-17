# Task 1 - Personal Introduction
# Concepts: input(), variables, strings, print(), formatted output

WIDTH = 40
LINE = "=" * WIDTH

# --- Collect user input ---
full_name = input("Full name: ").strip()

# Keep asking until the age is a valid whole number
while True:
    age_text = input("Age: ").strip()
    if age_text.isdigit():
        age = int(age_text)
        break
    print("Please enter your age as a number (e.g. 21).")

city = input("City: ").strip()
university = input("University: ").strip()
department = input("Department: ").strip()
favorite_language = input("Favorite programming language: ").strip()
goal = input("One programming goal: ").strip()

# --- Display the professional introduction ---
print()
print(LINE)
print("STUDENT INTRODUCTION".center(WIDTH))
print(LINE)
print()
print(f"My name is {full_name}.")
print(f"I am {age} years old.")
print(f"I live in {city}.")
print(f"I study {department} at {university}.")
print(f"My favorite programming language is {favorite_language}.")
print()
print("My programming goal:")
print(goal)
print()
print(LINE)
