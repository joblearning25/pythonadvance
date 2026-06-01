"""
LESSON 3C: PARAMETERS

Parameters allow us to pass data
into a function.
"""

print("=" * 50)
print("PARAMETERS")
print("=" * 50)


def greet(name):
    print(f"Welcome {name}")


greet("John")
greet("Mary")
greet("Peter")


def add_numbers(num1, num2):

    total = num1 + num2

    print("Total:", total)


add_numbers(10, 20)

add_numbers(50, 30)

add_numbers(100, 200)