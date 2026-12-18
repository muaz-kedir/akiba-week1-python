# Task 2 - Student ID Card
# Concepts: variables, strings, integers, formatted output

# --- Collect user input ---
name = input("Student name: ").strip()
student_id = input("Student ID: ").strip()
department = input("Department: ").strip()

# Year is stored as an integer, so keep asking until it is a valid number
while True:
    year_text = input("Year: ").strip()
    if year_text.isdigit():
        year = int(year_text)
        break
    print("Please enter the year as a number (e.g. 1).")

university = input("University: ").strip()
phone = input("Phone number: ").strip()  # a string, so leading 0 is kept

# --- Build the card lines ---
title = "AKIBA STUDENT CARD"
lines = [
    f"Name: {name}",
    f"ID: {student_id}",
    f"Department: {department}",
    f"Year: {year}",
    f"University: {university}",
    f"Phone: {phone}",
]

# Card width adapts to the longest line (minimum 30 characters)
inner_width = max(30, len(title), *(len(line) for line in lines)) + 2
border = "+" + "-" * inner_width + "+"

# --- Display the card ---
print()
print(border)
print("|" + title.center(inner_width) + "|")
print(border)
for line in lines:
    print("| " + line.ljust(inner_width - 1) + "|")
print(border)