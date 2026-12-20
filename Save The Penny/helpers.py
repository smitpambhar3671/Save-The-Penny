"""helpers.py - user-defined module (Version 1): constants and input checks."""
import math

CATEGORIES = ("Food", "Travel", "Study", "Fun", "Other")


def fmt(value):
    """Show 1800.0 as 1800 and 12.5 as 12.5."""
    return f"{value:.2f}".rstrip("0").rstrip(".")


def ask_amount(prompt):
    """Keep asking until the user types a number greater than zero."""
    while True:
        try:
            value = float(input(prompt))
            if not math.isfinite(value):
                raise ValueError
            if value <= 0:
                print("Amount must be more than zero. Try again.")
            else:
                return value
        except ValueError:
            print("Please enter a valid number (example: 250).")


def ask_category():
    """Keep asking until the user types one of the allowed categories."""
    while True:
        text = input("Enter category (" + ", ".join(CATEGORIES) + "): ").strip().title()
        if text in CATEGORIES:
            return text
        print("Wrong category. Choose from:", ", ".join(CATEGORIES))


def mood_for(percent):
    """Return (mood, message) for the percentage of budget used."""
    if percent < 50:
        return "Happy", "Great going!"
    elif percent < 80:
        return "Okay", "Keep an eye on it."
    elif percent <= 100:
        return "Worried", "Slow down!"
    else:
        return "Broke", "Piggy is empty!"
