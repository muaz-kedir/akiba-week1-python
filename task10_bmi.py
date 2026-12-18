# Task 10 - BMI Health Information
# Concepts: float(), arithmetic, formulas, formatted output

WIDTH = 32
LINE = "=" * WIDTH


def read_positive_number(prompt):
    """Ask until the user enters a number greater than zero."""
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number (e.g. 60 or 1.70).")
            continue
        if value > 0:
            return value
        print("The value must be greater than zero.")


def clean(number):
    """Show 60.0 as 60, but keep 62.5 as 62.5."""
    return f"{number:g}"


# --- Collect user input ---
name = input("Name: ").strip()
weight = read_positive_number("Weight (kg): ")
height = read_positive_number("Height (m): ")

# --- Calculation: BMI = weight / (height x height) ---
bmi = weight / (height * height)

# --- Display the report ---
print()
print(LINE)
print("BMI REPORT".center(WIDTH))
print(LINE)
print()
print(f"Name: {name}")
print(f"Weight: {clean(weight)} kg")
print(f"Height: {height:.2f} m")
print()
print(f"BMI: {bmi:.2f}")
print(LINE)
