"""
LESSON 1F: DICTIONARIES

Dictionaries store data as key-value pairs.

They use curly braces {}.
"""

print("=" * 50)
print("DICTIONARIES")
print("=" * 50)

student = {
    "name": "John",
    "age": 20,
    "course": "Django"
}

print(student)

# Access using keys

print(student["name"])

# Safer access

print(student.get("age"))

# Add new key

student["email"] = "john@gmail.com"

# Update value

student["age"] = 21

print(student)

# Dictionary methods

print(student.keys())
print(student.values())
print(student.items())