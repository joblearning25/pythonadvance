"""
LESSON 3d: RETURN VALUES

The return statement sends
a value back to the caller.
"""

print("=" * 50)
print("RETURN VALUES")
print("=" * 50)


def add_numbers(num1, num2):

    total = num1 + num2

    return total


result = add_numbers(10, 20)

print(result)

print(add_numbers(100, 50))