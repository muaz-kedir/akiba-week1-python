# Task 4 - Temperature Station
# Concepts: float(), arithmetic, formatted output


def read_number(prompt):
    """Ask until the user enters a valid number (negatives allowed)."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number (e.g. 25 or -3.5).")


def clean(number):
    """Show 77.0 as 77, but keep 77.9 as 77.9 (rounded to 2 decimals)."""
    return f"{round(number, 2):g}"


# --- Celsius -> Fahrenheit ---
celsius = read_number("Temperature in Celsius (°C): ")
fahrenheit = (celsius * 9 / 5) + 32

print()
print(f"Celsius: {clean(celsius)}°C")
print(f"Fahrenheit: {clean(fahrenheit)}°F")

# --- Bonus: Fahrenheit -> Celsius ---
print()
print("--- Bonus: Fahrenheit to Celsius ---")
fahrenheit_input = read_number("Temperature in Fahrenheit (°F): ")
celsius_result = (fahrenheit_input - 32) * 5 / 9

print()
print(f"Fahrenheit: {clean(fahrenheit_input)}°F")
print(f"Celsius: {clean(celsius_result)}°C")