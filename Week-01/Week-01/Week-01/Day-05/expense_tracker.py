import csv
import json
import os

transactions = []


def add_transaction():
    try:
        transaction_type = input("Enter income or expense: ").lower()

        if transaction_type not in ["income", "expense"]:
            print("Invalid transaction type!")
            return

        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be positive!")
            return

        category = input("Enter category: ")
        description = input("Enter description: ")

        transaction = {
            "type": transaction_type,
            "amount": amount,
            "category": category,
            "description": description
        }

        transactions.append(transaction)
        print("Transaction added successfully!")

    except ValueError:
        print("Please enter a valid amount.")


def view_transactions():
    if not transactions:
        print("No transactions found.")
        return

    for transaction in transactions:
        print(transaction)


def show_summary():
    income = sum(
        t["amount"] for t in transactions
        if t["type"] == "income"
    )

    expenses = sum(
        t["amount"] for t in transactions
        if t["type"] == "expense"
    )

    print("\nTotal Income:", income)
    print("Total Expenses:", expenses)
    print("Balance:", income - expenses)


def search_transaction():
    category = input("Enter category to search: ").lower()

    results = [
        t for t in transactions
        if t["category"].lower() == category
    ]

    if results:
        for transaction in results:
            print(transaction)
    else:
        print("No matching transactions found.")


def export_csv():
    try:
        with open("transactions.csv", "w", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "type", "amount", "category", "description"
                ]
            )

            writer.writeheader()
            writer.writerows(transactions)

        print("CSV file exported successfully!")

    except OSError as error:
        print("CSV export failed:", error)


def export_json():
    try:
        with open("transactions.json", "w") as file:
            json.dump(transactions, file, indent=4)

        print("JSON file exported successfully!")

    except OSError as error:
        print("JSON export failed:", error)


def import_csv():
    try:
        with open("transactions.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                transactions.append(row)

        print("CSV imported successfully!")

    except FileNotFoundError:
        print("CSV file not found!")

    except (ValueError, KeyError, OSError) as error:
        print("CSV import failed:", error)


def import_json():
    try:
        with open("transactions.json", "r") as file:
            data = json.load(file)

        if not isinstance(data, list):
            print("Invalid JSON format!")
            return

        transactions.extend(data)
        print("JSON imported successfully!")

    except FileNotFoundError:
        print("JSON file not found!")

    except (json.JSONDecodeError, OSError) as error:
        print("JSON import failed:", error)


while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. Show Summary")
    print("4. Search Transaction")
    print("5. Export CSV")
    print("6. Export JSON")
    print("7. Import CSV")
    print("8. Import JSON")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_transaction()
    elif choice == "2":
        view_transactions()
    elif choice == "3":
        show_summary()
    elif choice == "4":
        search_transaction()
    elif choice == "5":
        export_csv()
    elif choice == "6":
        export_json()
    elif choice == "7":
        import_csv()
    elif choice == "8":
        import_json()
    elif choice == "9":
        print("Thank you for using Expense Tracker!")
        break
    else:
        print("Invalid choice!")
