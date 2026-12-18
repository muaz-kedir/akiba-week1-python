# Mini Project - Student Profile System
# Concepts: input(), variables, data types, strings, print(), formatted output

WIDTH = 48
LINE = "=" * WIDTH
LABEL_WIDTH = 22  # space reserved for the label column


def read_age(prompt):
    """Ask until the user enters a whole number (stored as an integer)."""
    while True:
        text = input(prompt).strip()
        if text.isdigit():
            return int(text)
        print("Please enter your age as a number (e.g. 21).")


def read_email(prompt):
    """Ask until the email at least looks like an email address."""
    while True:
        text = input(prompt).strip()
        if "@" in text and "." in text:
            return text
        print("Please enter a valid email (e.g. ahmed@example.com).")


def profile_line(label, value):
    """One profile row: label on the left, value aligned in a second column."""
    return f"{label:<{LABEL_WIDTH}}{value}"


# --- Collect user input ---
full_name = input("Full name: ").strip()
age = read_age("Age: ")
student_id = input("Student ID: ").strip()
city = input("City: ").strip()
university = input("University: ").strip()
department = input("Department: ").strip()
email = read_email("Email: ")
# a string, so a leading 0 is kept
phone_number = input("Phone number: ").strip()
favorite_language = input("Favorite programming language: ").strip()
programming_goal = input("Programming goal: ").strip()

# --- Display the profile ---
print()
print(LINE)
print("AKIBA STUDENT PROFILE".center(WIDTH))
print(LINE)
print()
print(profile_line("Name:", full_name))
print(profile_line("Student ID:", student_id))
print(profile_line("Age:", age))
print(profile_line("City:", city))
print(profile_line("University:", university))
print(profile_line("Department:", department))
print(profile_line("Email:", email))
print(profile_line("Phone:", phone_number))
print(profile_line("Favorite Language:", favorite_language))
print()
print("Programming Goal:")
print(programming_goal)
print()
print(LINE)
