"""
ASSIGNMENT 3

MILK PAYMENT CALCULATOR
"""

print("=" * 50)
print("MILK PAYMENT CALCULATOR")
print("=" * 50)


def calculate_payment(litres, price_per_litre):

    return litres * price_per_litre


farmer_name = input("Enter Farmer Name: ")

litres = float(input("Enter Litres Delivered: "))

price_per_litre = float(input("Enter Price Per Litre: "))

payment = calculate_payment(
    litres,
    price_per_litre
)

print("\nPAYMENT SUMMARY")

print(f"Farmer: {farmer_name}")
print(f"Litres: {litres}")
print(f"Price Per Litre: KES {price_per_litre}")
print(f"Total Payment: KES {payment}")