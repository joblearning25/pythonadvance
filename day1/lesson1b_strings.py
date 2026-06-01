"""
LESSON 1B: STRINGS

A string is a sequence of characters enclosed in quotes.
"""

print("=" * 50)
print("STRINGS")
print("=" * 50)

message = "Welcome To Django"

print(message)

# Length of a string

print(len(message))

# Convert to uppercase

print(message.upper())

# Convert to lowercase

print(message.lower())

# Capitalize words

print(message.title())

# Replace text

print(message.replace("Django", "Python"))

# Access characters using indexes

print(message[0])
print(message[1])

# Negative indexing

print(message[-1])

# String slicing

print(message[0:7])

# String concatenation

first_name = "John"
last_name = "Doe"

full_name = first_name + " " + last_name

print(full_name)