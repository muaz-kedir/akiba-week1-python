# Task 8 - Exam Result Report
# Concepts: input, numbers, arithmetic, formatting

WIDTH = 40
DOUBLE_LINE = "=" * WIDTH
SINGLE_LINE = "-" * WIDTH
LABEL_WIDTH = 14  # space reserved for the label column


def read_score(subject):
    """Ask until the user enters a score between 0 and 100."""
    while True:
        try:
            score = float(input(f"{subject} score (0-100): ").strip())
        except ValueError:
            print("Please enter a valid number (e.g. 85 or 72.5).")
            continue
        if 0 <= score <= 100:
            return score
        print("The score must be between 0 and 100.")


def clean(number):
    """Show 85.0 as 85, but keep 72.5 as 72.5."""
    return f"{number:g}"


# --- Collect user input ---
student = input("Student name: ").strip()
python_score = read_score("Python")
english_score = read_score("English")
math_score = read_score("Mathematics")

# --- Calculation ---
average = (python_score + english_score + math_score) / 3

# --- Display the report ---
print()
print(DOUBLE_LINE)
print("STUDENT RESULT".center(WIDTH))
print(DOUBLE_LINE)
print()
print(f"Student: {student}")
print()
print(f"{'Python:':<{LABEL_WIDTH}}{clean(python_score)}")
print(f"{'English:':<{LABEL_WIDTH}}{clean(english_score)}")
print(f"{'Mathematics:':<{LABEL_WIDTH}}{clean(math_score)}")
print(SINGLE_LINE)
print(f"{'Average:':<{LABEL_WIDTH}}{average:.2f}")
print(DOUBLE_LINE)
