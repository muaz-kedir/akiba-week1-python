# Task 7 - Travel Planner
# Concepts: float(), arithmetic, real-world calculations


def read_positive_number(prompt):
    """Ask until the user enters a number greater than zero."""
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid number (e.g. 100 or 62.5).")
            continue
        if value > 0:
            return value
        print("The value must be greater than zero.")


def clean(number):
    """Show 100.0 as 100, but keep 62.5 as 62.5."""
    return f"{number:g}"


def plural(count, word):
    """Return '1 hour' or '2 hours'."""
    return f"{count} {word}" if count == 1 else f"{count} {word}s"


# --- Collect user input ---
destination = input("Destination: ").strip()
distance = read_positive_number("Distance (km): ")
speed = read_positive_number("Average speed (km/h): ")

# --- Calculation: Time = Distance / Speed ---
hours_decimal = distance / speed

# Bonus: convert to whole hours and minutes
total_minutes = round(hours_decimal * 60)
hours, minutes = divmod(total_minutes, 60)

# --- Display the results ---
print()
print(f"Destination: {destination}")
print(f"Distance: {clean(distance)} km")
print(f"Average Speed: {clean(speed)} km/h")
print()
print(f"Estimated Travel Time: {round(hours_decimal, 2):g} hours")

# Bonus output
if hours == 0:
    print(f"In hours and minutes: {plural(minutes, 'minute')}")
elif minutes == 0:
    print(f"In hours and minutes: {plural(hours, 'hour')}")
else:
    print(f"In hours and minutes: {plural(hours, 'hour')} "
          f"{plural(minutes, 'minute')}")
