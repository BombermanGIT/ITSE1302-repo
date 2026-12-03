#!/usr/bin/env python3
# Ran into an odd issue trying to import library, so I went to alternative method...see line 14.
def main():
    print("Welcome to your Budget Tracker App!")
    print("Where we will see how broke you are!")
    print("-" * 40)
    print()

    income = get_income()
    expenses = get_expenses()

    total_expenses = sum(expenses)
    remaining_budget = income - total_expenses
    # Using format function to format output as appropriate currency.
    print()
    print("Budget Results")
    print("-" * 40)
    print(f"Total Income: ${income:,.2f}")
    print(f"Total Expenses: ${total_expenses:,.2f}")
    print(f"Remaining Budget: ${remaining_budget:,.2f}")

    print()
    print("Complete List of Expenses")
    print("-" * 40)

    for i, expense in enumerate(expenses, start=1):
        print(f"Expense {i}: ${expense:,.2f}")

    print()
    print("Completed by, Daniel Brown.")

def get_income():
    while True:
        user_input = input("Please enter your total income: ")
        try:
            income = float(user_input)
        except ValueError:
            print(f"That {user_input} is not valid. Please enter a valid income amount!")
            continue

        if income < 0:
            print("The income cannot be negative! Try again or stop spending so hard!")
            continue

        return income

def get_expenses():
    expenses = []
    while True:
        user_input = input("Enter an expense (or type 'done' to finish): ")

        if user_input.strip().lower() == "done":
            return expenses

        try:
            expense = float(user_input)
        except ValueError:
            print(f"That {user_input} is not valid. Please put in a regular number or type 'done.'")
            continue

        if expense < 0:
            print("A negative number is not allowed.")
            continue

        expenses.append(expense)

if __name__ == "__main__":
    main()
