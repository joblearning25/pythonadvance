"""
LESSON 1E: TUPLES

A tuple is a collection of ordered items.

Tuples use parentheses ().

Unlike lists, tuples are immutable, meaning
their values cannot be changed after creation.

Tuples are useful for storing fixed data that
should remain constant throughout a program.
"""

# Tuples are suitable here because these values

# are intended to remain fixed.

agricultural_counties = ("Nakuru","Uasin Gishu","Nyandarua","Meru","Kirinyaga","Kiambu","Trans Nzoia","Nandi")

print("Agricultural Counties:")
print(agricultural_counties)

# INDEXING- Indexing starts from 0


print("First County:", agricultural_counties[0])
print("Second County:", agricultural_counties[1])
print("Third County:", agricultural_counties[2])

# NEGATIVE INDEXING-indexes start from the end

print("Last County:", agricultural_counties[-1])
print("Second Last County:", agricultural_counties[-2])

# SLICING-Slicing allows us to extract a portion of the tuple


print("First Three Counties:")
print(agricultural_counties[0:3])

print("\nMiddle Counties:")
print(agricultural_counties[2:5])

print("\nLast Three Counties:")
print(agricultural_counties[-3:])

# ==================================================

# LENGTH- len() returns the number of items

print("Number of Counties:", len(agricultural_counties))


# MEMBERSHIP TESTING- Check whether an item exists in a tuple


print("Nakuru" in agricultural_counties)
print("Nairobi" in agricultural_counties)

# TUPLE UNPACKING- Assign tuple values to variables

county1, county2, county3, county4, county5, county6, county7, county8 = agricultural_counties

print("\nTUPLE UNPACKING")

print(county1)
print(county2)
print(county3)

# IMMUTABILITY
# Tuples cannot be modified after creation

# agricultural_counties[0] = "Nairobi"

# The statement above would raise a TypeError

print("\nTuples are immutable.")
print("Their values cannot be changed after creation.")
