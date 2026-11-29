# Lists

fruits = ["apple", "banana", "orange"]

print("LIST OPERATIONS")
print("----------------------")

print("Fruits:", fruits)

# Append an item to the list
fruits.append("grape")
print("Fruits after appending:", fruits)

# Remove an item from the list
fruits.remove("banana")
print("Fruits after removing 'banana':", fruits)

# Insert an item at a specific index
fruits.insert(1, "kiwi")
print("Fruits after inserting 'kiwi':", fruits)

# Sort the list
fruits.sort()
print("Fruits after sorting:", fruits)

# Pop an item from the list
popped_fruit = fruits.pop()
print("Popped Fruit:", popped_fruit)
print("Fruits after popping:", fruits)

# Count the occurrences of an item in the list
count_apple = fruits.count("apple")
print("Count of 'apple':", count_apple) 

# Index of an item in the list
index_orange = fruits.index("orange")
print("Index of 'orange':", index_orange)

# Reverse the list
fruits.reverse()
print("Fruits after reversing:", fruits)

# Clear the list
fruits.clear()
print("Fruits after clearing:", fruits)