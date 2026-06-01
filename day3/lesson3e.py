"""
LESSON 3e: FUNCTIONS WITH INPUT

Functions can receive values
from user input.
"""

print("=" * 50)
print("FUNCTIONS WITH INPUT")
print("=" * 50)


def add_numbers(num1, num2):

    return num1 + num2


number1 = int(input("Enter First Number: "))
number2 = int(input("Enter Second Number: "))

result = add_numbers(number1, number2)

print("Total:", result)