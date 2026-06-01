"""
LESSON 1D: LISTS

A list is a collection of ordered items.

Lists use square brackets [].

Lists are mutable, meaning their values
can be added, updated, or removed.
"""

# A list of farmers registered in a milk collection centre

farmers = ["John", "Mary", "Peter", "Jane", "Samuel"]

print("Registered Farmers:")
print(farmers)

# INDEXING - Indexing starts from 0

print("\nINDEXING")

print("First Farmer:", farmers[0])
print("Second Farmer:", farmers[1])
print("Third Farmer:", farmers[2])

# NEGATIVE INDEXING - Indexes start from the end

print("\nNEGATIVE INDEXING")

print("Last Farmer:", farmers[-1])
print("Second Last Farmer:", farmers[-2])

# SLICING - Extract a portion of the list

print("\nSLICING")

print("First Three Farmers:")
print(farmers[0:3])

print("\nMiddle Farmers:")
print(farmers[1:4])

print("\nLast Two Farmers:")
print(farmers[-2:])

# LENGTH - len() returns the number of items

print("\nLENGTH")

print("Number of Farmers:", len(farmers))

# MEMBERSHIP TESTING - Check whether an item exists

print("\nMEMBERSHIP TESTING")

print("John" in farmers)
print("David" in farmers)

# LIST METHODS

print("\nLIST METHODS")

# append() adds an item to the end of the list

farmers.append("David")

print("After append():")
print(farmers)

# insert() adds an item at a specific position

farmers.insert(1, "Grace")

print("\nAfter insert():")
print(farmers)

# remove() removes a specific item

farmers.remove("Mary")

print("\nAfter remove():")
print(farmers)

# pop() removes and returns the last item

removed_farmer = farmers.pop()

print("\nRemoved Farmer:")
print(removed_farmer)

print("\nAfter pop():")
print(farmers)

# sort() arranges items alphabetically

farmers.sort()

print("\nAfter sort():")
print(farmers)

# reverse() reverses the order of items

farmers.reverse()

print("\nAfter reverse():")
print(farmers)

# MUTABILITY - Lists can be changed after creation

print("\nMUTABILITY")

farmers[0] = "Joseph"

print("After Updating First Farmer:")
print(farmers)

print("\nLists are mutable.")
print("Their values can be added, removed, or changed.")
