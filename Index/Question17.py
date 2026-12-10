# List comprehension
list1 = [x for x in range(1, 6)]
print("List:", list1)

# Tuple comprehension
tuple1 = tuple(x for x in range(1, 6))
print("Tuple:", tuple1)

# Set comprehension
set1 = {x for x in range(1, 6)}
print("Set:", set1)

# Dictionary comprehension
dict1 = {x: x*x for x in range(1, 6)}
print("Dictionary:", dict1)