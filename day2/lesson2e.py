"""
LESSON 2E: FOR LOOPS

A for loop is used to repeat an action
for each item in a sequence.

Syntax:

for item in sequence:
    code
"""

print("=" * 50)
print("FOR LOOPS")
print("=" * 50)

# A list of farmers

farmers = ["John", "Mary", "Peter", "Jane"]

# The loop runs once for each farmer

for farmer in farmers:
    print(farmer)

print("\nLoop Finished")


"""
ASSIGNMENT: WEEKLY MILK COLLECTION REPORT

Requirements:

1. Create a list containing milk deliveries for 7 days.
2. Use a for loop to display each day's collection.
3. Calculate the total litres collected.
4. Display the total at the end.
"""

milk_collections = [25, 30, 28, 35, 40, 32, 38]

