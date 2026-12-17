# Task 5 - Ethiopian Shopping Receipt
# Concepts: numbers, multiplication, strings, formatted output

WIDTH = 40
DOUBLE_LINE = "=" * WIDTH
SINGLE_LINE = "-" * WIDTH


def read_price(prompt):
    """Ask until the user enters a price greater than zero."""
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("Please enter a valid price (e.g. 100 or 49.50).")
            continue
        if value > 0:
            return value
        print("The price must be greater than zero.")


def read_quantity(prompt):
    """Ask until the user enters a whole number greater than zero."""
    while True:
        text = input(prompt).strip()
        if text.isdigit() and int(text) > 0:
            return int(text)
        print("Please enter a whole number greater than zero (e.g. 3).")


def read_product(number):
    """Collect one product's details and return them as a tuple."""
    print(f"\n--- Product {number} ---")
    name = input("Product name: ").strip()
    price = read_price("Price (ETB): ")
    quantity = read_quantity("Quantity: ")
    return name, price, quantity


def clean(number):
    """Show 300.0 as 300, but keep 49.5 as 49.5."""
    return f"{number:g}"


# --- Collect user input ---
customer = input("Customer name: ").strip()
name1, price1, qty1 = read_product(1)
name2, price2, qty2 = read_product(2)  # Bonus: second product

# --- Calculations ---
total = (price1 * qty1) + (price2 * qty2)

# --- Display the receipt ---
print()
print(DOUBLE_LINE)
print("RECEIPT".center(WIDTH))
print(DOUBLE_LINE)
print()
print(f"Customer: {customer}")
print()
print(f"{'Product':<16}{'Price':<14}{'Qty'}")
print(SINGLE_LINE)
print(f"{name1:<16}{clean(price1) + ' ETB':<14}{qty1}")
print(f"{name2:<16}{clean(price2) + ' ETB':<14}{qty2}")
print()
print(f"{'Total:':<16}{clean(total) + ' ETB'}")
print()
print("Thank you for shopping!")
print(DOUBLE_LINE)
