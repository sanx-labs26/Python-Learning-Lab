# Sets

unique_numbers = {1, 2, 3, 4, 5}
print("SET OPERATIONS")
print("----------------------")

print("Unique Numbers:", unique_numbers)

# Add an item to the set
unique_numbers.add(6)
print("Unique Numbers after adding 6:", unique_numbers)

# Remove an item from the set
unique_numbers.remove(3)
print("Unique Numbers after removing 3:", unique_numbers)

# Update the set with another set
unique_numbers.update({7, 8, 9})
print("Unique Numbers after updating:", unique_numbers)

# Pop an item from the set
popped_number = unique_numbers.pop()
print("Popped Number:", popped_number)
print("Unique Numbers after popping:", unique_numbers)

# Clear the set
unique_numbers.clear()
print("Unique Numbers after clearing:", unique_numbers)

# Union of two sets
set_a = {1, 2, 3}
set_b = {3, 4, 5}
union_set = set_a.union(set_b)
print("Union of Set A and Set B:", union_set)

# Intersection of two sets
intersection_set = set_a.intersection(set_b)
print("Intersection of Set A and Set B:", intersection_set)

# Difference of two sets
difference_set = set_a.difference(set_b)
print("Difference of Set A and Set B:", difference_set)

