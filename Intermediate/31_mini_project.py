"""Topic 31: Mini project - Expense tracker"""

import csv
import sqlite3


def connect(path="expenses.db"):
    db = sqlite3.connect(path)
    db.execute(
        "CREATE TABLE IF NOT EXISTS expenses "
        "(id INTEGER PRIMARY KEY, item TEXT, amount REAL)"
    )
    return db


def add_expense(db, item, amount):
    if not item or not 0 < amount < float("inf"):
        raise ValueError("Enter an item and a positive amount")
    with db:                                   # commits automatically
        db.execute(
            "INSERT INTO expenses (item, amount) VALUES (?, ?)", (item, amount)
        )


def all_expenses(db):
    return db.execute("SELECT item, amount FROM expenses ORDER BY id").fetchall()


def export_csv(db, path="expenses.csv"):
    with open(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["item", "amount"])
        writer.writerows(all_expenses(db))


def main():
    db = connect()
    while True:
        print("\n1) Add  2) Show  3) Export CSV  4) Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            item = input("Item: ").strip()
            try:
                add_expense(db, item, float(input("Amount: ")))
            except ValueError:
                print("Enter an item and a positive amount.")
        elif choice == "2":
            rows = all_expenses(db)
            for item, amount in rows:
                print(f"{item}: {amount:.2f}")
            print(f"Total: {sum(amount for _, amount in rows):.2f}")
        elif choice == "3":
            export_csv(db)
            print("Saved expenses.csv")
        elif choice == "4":
            break
        else:
            print("Please choose 1 to 4.")

    db.close()


if __name__ == "__main__":
    main()

# PRACTICE
# 1. Add an option to delete an expense.
# 2. Add a category column and show a total for each category.
