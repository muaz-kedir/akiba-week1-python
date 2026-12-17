# Task 6 - Employee Payslip
# Concepts: variables, arithmetic, numeric input, formatting

WIDTH = 40
DOUBLE_LINE = "=" * WIDTH
SINGLE_LINE = "-" * WIDTH
LABEL_WIDTH = 22   # space reserved for the label column
AMOUNT_WIDTH = 10  # space reserved for the right-aligned amount


def read_amount(prompt, allow_zero=False):
    """Ask until the user enters a valid, non-negative amount."""
    while True:
        try:
            value = float(input(prompt).strip().replace(",", ""))
        except ValueError:
            print("Please enter a valid amount (e.g. 12000 or 1500.50).")
            continue
        if value > 0 or (allow_zero and value == 0):
            return value
        print("The amount must be greater than zero." if not allow_zero
              else "The amount cannot be negative.")


def money(number):
    """Format with thousands separators: 12000 -> 12,000 ; 1500.5 -> 1,500.50"""
    if number == int(number):
        return f"{int(number):,}"
    return f"{number:,.2f}"


def line(label, amount):
    """One payslip row: label on the left, amount aligned on the right."""
    return f"{label:<{LABEL_WIDTH}}{money(amount):>{AMOUNT_WIDTH}} ETB"


# --- Collect user input ---
employee = input("Employee name: ").strip()
basic_salary = read_amount("Basic salary (ETB): ")
transport_allowance = read_amount(
    "Transport allowance (ETB): ", allow_zero=True)
food_allowance = read_amount("Food allowance (ETB): ", allow_zero=True)

# --- Calculation ---
gross_salary = basic_salary + transport_allowance + food_allowance

# --- Display the payslip ---
print()
print(DOUBLE_LINE)
print("EMPLOYEE PAYSLIP".center(WIDTH))
print(DOUBLE_LINE)
print()
print(f"Employee: {employee}")
print()
print(line("Basic Salary:", basic_salary))
print(line("Transport Allowance:", transport_allowance))
print(line("Food Allowance:", food_allowance))
print(SINGLE_LINE)
print(line("Gross Salary:", gross_salary))
print(DOUBLE_LINE)
