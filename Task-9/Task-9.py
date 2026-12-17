# Task 9 - Currency Exchange Desk
# Concepts: variables, constants by convention, arithmetic, formatting

WIDTH = 30
LINE = "=" * WIDTH

# The fixed rate is stored ONCE here and reused everywhere below.
exchange_rate = 150  # 1 USD = 150 ETB


def read_amount(prompt, default=None):
    """Ask until the user enters a number greater than zero.
    If a default is given, pressing Enter keeps it."""
    while True:
        text = input(prompt).strip().replace(",", "")
        if text == "" and default is not None:
            return default
        try:
            value = float(text)
        except ValueError:
            print("Please enter a valid number (e.g. 100 or 149.5).")
            continue
        if value > 0:
            return value
        print("The value must be greater than zero.")


def money(number):
    """Format with thousands separators: 15000 -> 15,000 ; 1234.5 -> 1,234.50"""
    if number == int(number):
        return f"{int(number):,}"
    return f"{number:,.2f}"


# --- Bonus: let the user change the exchange rate (Enter keeps the default) ---
exchange_rate = read_amount(
    f"Exchange rate, ETB per 1 USD (press Enter for {exchange_rate}): ",
    default=exchange_rate,
)

# --- Collect user input ---
usd_amount = read_amount("Amount in USD: ")

# --- Calculation ---
etb_amount = usd_amount * exchange_rate

# --- Display the result ---
print()
print(LINE)
print("CURRENCY EXCHANGE".center(WIDTH))
print(LINE)
print()
print(f"USD Amount: {money(usd_amount)}")
print()
print(f"Exchange Rate: 1 USD = {money(exchange_rate)} ETB")
print()
print(f"ETB Amount: {money(etb_amount)} ETB")
print(LINE)
