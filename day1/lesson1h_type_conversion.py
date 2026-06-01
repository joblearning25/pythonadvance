"""
LESSON 1H: TYPE CONVERSION

Type conversion allows us to change one data type into another.
"""

print("=" * 50)
print("TYPE CONVERSION")
print("=" * 50)

# Converting a string to an integer

age_text = "25"

print(type(age_text))

age = int(age_text)

print(age)
print(type(age))

# Converting a string to a float

price_text = "99.99"

price = float(price_text)

print(price)
print(type(price))

# Converting an integer to a string

number = 100

number_text = str(number)

print(number_text)
print(type(number_text))

# Why type conversion is useful

age = "25"

# Convert before doing calculations

age = int(age)

next_year_age = age + 1

print("Next year age:", next_year_age)