"""
Assignment 1K: USER INPUT

Milk Collection System
Using Lists and Dictionaries
"""

print("=" * 60)
print("MILK COLLECTION SYSTEM")
print("=" * 60)

farmer_name = input("Enter Farmer Name: ")

morning_milk = float(input("Morning Collection (Litres): "))

evening_milk = float(input("Evening Collection (Litres): "))

price_per_litre = float(input("Price Per Litre: "))

# Store milk deliveries in a list

deliveries = [morning_milk, evening_milk]

# Calculate totals

total_litres = sum(deliveries)

total_amount = total_litres * price_per_litre

# Store everything in a dictionary

farmer = {
"name": farmer_name,
"deliveries": deliveries,
"total_litres": total_litres,
"price_per_litre": price_per_litre,
"total_amount": total_amount
}

print("\n" + "=" * 60)
print("COLLECTION SUMMARY")
print("=" * 60)

print(f"Farmer Name      : {farmer['name']}")
print(f"Morning Milk     : {farmer['deliveries'][0]} L")
print(f"Evening Milk     : {farmer['deliveries'][1]} L")
print(f"Total Litres     : {farmer['total_litres']} L")
print(f"Price Per Litre  : KES {farmer['price_per_litre']:.2f}")
print(f"Amount Payable   : KES {farmer['total_amount']:.2f}")

print("=" * 60)
