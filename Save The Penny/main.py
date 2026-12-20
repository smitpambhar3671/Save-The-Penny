"""Save the Penny - Personal Expense Tracker (Version 1: Simple & beginner friendly)."""
from datetime import date

import matplotlib.pyplot as plt
import pandas as pd

import helpers

CSV_FILE = "expenses.csv"
COLUMNS = ["date", "amount", "category", "note"]


class Piggy:
    """The virtual pet. Its mood and badges depend on the spending."""

    def __init__(self, budget, expenses):
        self.budget = budget
        self.expenses = expenses          # list of dictionaries

    def total_spent(self):
        return sum(e["amount"] for e in self.expenses)

    def money_left(self):
        return self.budget - self.total_spent()

    def percent_used(self):
        return self.total_spent() / self.budget * 100

    def mood(self):
        return helpers.mood_for(self.percent_used())

    def badges(self):
        earned = []
        count = len(self.expenses)
        if count >= 1:
            earned.append("First Step")
        if count >= 10:
            earned.append("Record Keeper")
        if count >= 10 and self.percent_used() < 80:
            earned.append("Smart Saver")
        return earned


def load_expenses():
    """Load expenses from the CSV file. A missing file is not an error."""
    try:
        df = pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        print("No saved file found. Starting with an empty list.")
        return []
    except pd.errors.EmptyDataError:
        print("Saved file is empty. Starting fresh.")
        return []

    expenses = []
    for _, row in df.iterrows():
        try:
            amount = float(row["amount"])
            category = str(row["category"]).strip().title()
            if amount <= 0 or category not in helpers.CATEGORIES:
                raise ValueError
            note = "" if pd.isna(row["note"]) else str(row["note"])
            expenses.append({"date": str(row["date"]), "amount": amount,
                             "category": category, "note": note})
        except (ValueError, KeyError):
            print("Skipped one bad row in the CSV file.")
    print(f"Loaded {len(expenses)} expense(s) from {CSV_FILE}.")
    return expenses


def save_expenses(expenses):
    try:
        pd.DataFrame(expenses, columns=COLUMNS).to_csv(CSV_FILE, index=False)
        print(f"Saved {len(expenses)} expense(s) to {CSV_FILE}.")
    except OSError as error:
        print("Could not save the file:", error)


def add_expense(expenses):
    amount = helpers.ask_amount("Enter amount: ")
    category = helpers.ask_category()
    note = input("Enter note: ").strip()
    expenses.append({"date": date.today().isoformat(), "amount": amount,
                     "category": category, "note": note})
    print("Expense added.")


def show_expenses(expenses):
    if not expenses:
        print("No expenses yet.")
        return
    print(f"{'No.':<4}{'Date':<12}{'Amount':>10}  {'Category':<9}Note")
    for i, e in enumerate(expenses, start=1):
        print(f"{i:<4}{e['date']:<12}{helpers.fmt(e['amount']):>10}  {e['category']:<9}{e['note']}")


def show_summary(piggy):
    print("Total spent :", helpers.fmt(piggy.total_spent()))
    print("Money left  :", helpers.fmt(piggy.money_left()))
    print(f"Budget used : {piggy.percent_used():g}%")


def pie_chart(expenses):
    if not expenses:
        print("Add some expenses first to draw the chart.")
        return
    totals = pd.DataFrame(expenses).groupby("category")["amount"].sum()
    plt.figure(figsize=(6, 6))
    plt.pie(totals, labels=totals.index, autopct="%1.1f%%", startangle=90)
    plt.title("Spending by Category")
    plt.savefig("pie_chart.png")
    print("Pie chart saved as pie_chart.png")
    plt.show()


def main():
    print("Welcome to Save the Penny!")
    budget = helpers.ask_amount("Enter monthly budget: ")
    piggy = Piggy(budget, load_expenses())

    while True:
        print("\n===== SAVE THE PIGGY =====")
        print("1. Add expense")
        print("2. Show expenses")
        print("3. Summary")
        print("4. Piggy's mood")
        print("5. My badges")
        print("6. Pie chart")
        print("0. Save and exit")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_expense(piggy.expenses)
        elif choice == "2":
            show_expenses(piggy.expenses)
        elif choice == "3":
            show_summary(piggy)
        elif choice == "4":
            mood, message = piggy.mood()
            print(f"Piggy is {mood}: {message}")
        elif choice == "5":
            earned = piggy.badges()
            print("Badges:", ", ".join(earned) if earned else "None yet. Add an expense!")
        elif choice == "6":
            pie_chart(piggy.expenses)
        elif choice == "0":
            save_expenses(piggy.expenses)
            print("Goodbye! Keep saving.")
            break
        else:
            print("Invalid choice. Please pick 0-6.")


if __name__ == "__main__":
    main()
