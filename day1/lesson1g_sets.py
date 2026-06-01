"""
LESSON 1G: SETS

Sets store unique values.

Duplicate values are automatically removed.
"""

print("=" * 50)
print("SETS")
print("=" * 50)

numbers = {1, 2, 3, 4, 5}

print(numbers)

# Add item

numbers.add(6)

# Remove item

numbers.remove(2)

print(numbers)

# Duplicate values

test = {1, 1, 1, 2, 2, 3}

print(test)