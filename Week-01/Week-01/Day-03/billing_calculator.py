# Billing and Discount Calculator

def calculate_total(price: float, quantity: int) -> float:
    return price * quantity


def calculate_discount(total: float) -> float:
    if total >= 5000:
        return total * 0.20
    elif total >= 3000:
        return total * 0.10
    elif total >= 1000:
        return total * 0.05
    else:
        return 0.0


def generate_bill(price: float, quantity: int) -> None:
    total = calculate_total(price, quantity)
    discount = calculate_discount(total)
    final_amount = total - discount

    print("\n===== CUSTOMER BILL =====")
    print("Price:", price)
    print("Quantity:", quantity)
    print("Total Amount:", total)
    print("Discount:", discount)
    print("Final Amount:", final_amount)


print("===== BILLING CALCULATOR =====")

price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))

if price <= 0 or quantity <= 0:
    print("Enter valid positive values.")
else:
    generate_bill(price, quantity)
