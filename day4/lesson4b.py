"""
LESSON 4F: CONSTRUCTOR PARAMETERS

Values can be supplied when
creating an object.

This allows each object to have
different data.

Attributes (self.litres)
Methods
Returning values
Reusability
"""

print("=" * 50)
print("CONSTRUCTOR PARAMETERS")
print("=" * 50)


class Farmer:

    def __init__(self, name, litres, price_per_litre):

        self.name = name
        self.litres = litres
        self.price_per_litre = price_per_litre

    def calculate_payment(self):

        return self.litres * self.price_per_litre

    def display_info(self):

        print(f"Farmer: {self.name}")
        print(f"Litres: {self.litres}")
        print(f"Price Per Litre: KES {self.price_per_litre}")
        print(f"Payment: KES {self.calculate_payment()}")


farmer1 = Farmer("John", 50, 60)

farmer1.display_info()

