import json
from datetime import datetime

expenses = []
incomes = []
balance_history = []
last_checked_expense_count = 0


# Save data to JSON file
def save_data():
    data = {
        "incomes": incomes,
        "expenses": expenses,
        "balance_history": balance_history
    }

    with open("expense_data.json", "w") as file:
        json.dump(data, file, indent=4)


# Load previous data from JSON file
def load_data():
    global expenses, incomes, balance_history
    global last_checked_expense_count

    try:
        with open("expense_data.json", "r") as file:
            data = json.load(file)

            incomes = data.get("incomes", [])
            expenses = data.get("expenses", [])
            balance_history = data.get("balance_history", [])

            last_checked_expense_count = len(expenses)

    except FileNotFoundError:
        print("No previous data found. Starting a new expense tracker.")


# Validate and format date
def get_valid_date():
    while True:
        date = input("Enter expense date (DDMMYYYY): ")

        if len(date) != 8 or not date.isdigit():
            print("Invalid date! Enter 8 digits in DDMMYYYY format.")
            continue

        formatted_date = date[:2] + "-" + date[2:4] + "-" + date[4:]

        try:
            datetime.strptime(formatted_date, "%d-%m-%Y")
            return formatted_date

        except ValueError:
            print("Invalid date! Please enter a valid date.")


# Load previous data when program starts
load_data()


print("===== PERSONAL EXPENSE TRACKER =====")

while True:
    print("\n1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. Show Balance")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Add Income
    if choice == "1":
        while True:
            try:
                amount = float(input("Enter income amount: "))

                if amount <= 0:
                    print("Amount must be greater than 0.")
                else:
                    break

            except ValueError:
                print("Invalid amount! Please enter a number.")

        income = {
            "amount": amount,
            "type": "Income"
        }

        incomes.append(income)
        save_data()

        print("Income added successfully!")

    # Add Expense
    elif choice == "2":
        while True:
            try:
                amount = float(input("Enter expense amount: "))

                if amount <= 0:
                    print("Amount must be greater than 0.")
                else:
                    break

            except ValueError:
                print("Invalid amount! Please enter a number.")

        category = input("Enter expense category: ")
        date = get_valid_date()

        expense = {
            "amount": amount,
            "category": category,
            "date": date
        }

        expenses.append(expense)
        save_data()

        print("Expense added successfully!")

    # View Transactions
    elif choice == "3":
        if len(expenses) == 0:
            print("No expenses found.")

        else:
            print("\n===== EXPENSES =====")

            for expense in expenses:
                print("Amount:", expense["amount"])
                print("Category:", expense["category"])
                print("Date:", expense["date"])
                print("--------------------")

    # Show Balance
    elif choice == "4":
        total_expense = 0
        total_income = 0

        for expense in expenses:
            total_expense += expense["amount"]

        for income in incomes:
            total_income += income["amount"]

        balance = total_income - total_expense

        print("\n===== BALANCE =====")
        print("Total Income:", total_income)
        print("Total Expense:", total_expense)
        print("Balance:", balance)

        if balance < 0:
            print("⚠️ Budget exceeded!")
        else:
            print("✅ You are within your budget.")

        # Save balance only if a new expense was added
        if len(expenses) > last_checked_expense_count:

            check_date = datetime.now().strftime("%d-%m-%Y")

            balance_history.append({
                "date": check_date,
                "balance": balance
            })

            last_checked_expense_count = len(expenses)

            save_data()

    # Exit
    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    # Invalid choice
    else:
        print("Invalid choice! Please try again.")