# Task 3 - Rectangle Workshop
# Concepts: numbers, arithmetic operators, input conversion


def read_positive_number(prompt):
    """Ask until the user enters a number greater than zero."""
    while True:
        text = input(prompt).strip()
        try:
            value = float(text)  # convert the input text to a number
        except ValueError:
            print("Please enter a valid number (e.g. 10 or 7.5).")
            continue
        if value > 0:
            return value
        print("The value must be greater than zero.")


def clean(number):
    """Show 50.0 as 50, but keep 52.75 as 52.75."""
    return f"{number:g}"


# --- Collect user input ---
length = read_positive_number("Length (m): ")
width = read_positive_number("Width (m): ")

# --- Calculations ---
area = length * width
perimeter = 2 * (length + width)

# --- Display results ---
print()
print(f"Length: {clean(length)}")
print(f"Width: {clean(width)}")
print()
print(f"Area: {clean(area)} m²")
print(f"Perimeter: {clean(perimeter)} m")