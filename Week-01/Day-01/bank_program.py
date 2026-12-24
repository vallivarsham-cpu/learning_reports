from decimal import Decimal, InvalidOperation

balance = Decimal("1000.00")

print("===== BANK MANAGEMENT SYSTEM =====")

while True:
    print("\n1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Available Balance: ₹", balance)

    elif choice == "2":
        try:
            amount = Decimal(input("Enter deposit amount: "))

            if not amount.is_finite() or amount <= 0:
                print("Enter a valid positive amount.")
            else:
                balance += amount
                print("Amount deposited successfully!")
                print("Current Balance: ₹", balance)

        except InvalidOperation:
            print("Invalid amount. Enter a number.")

    elif choice == "3":
        try:
            amount = Decimal(input("Enter withdrawal amount: "))

            if not amount.is_finite() or amount <= 0:
                print("Enter a valid positive amount.")

            elif amount > balance:
                print("Insufficient balance!")

            else:
                balance -= amount
                print("Withdrawal successful!")
                print("Remaining Balance: ₹", balance)

        except InvalidOperation:
            print("Invalid amount. Enter a number.")

    elif choice == "4":
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid choice. Try again.")
