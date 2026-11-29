# Tuples

colors = ("red", "green", "blue")
print("TUPLE OPERATIONS")
print("----------------------")

print("Colors:", colors)

# Access an item in the tuple
print("First color:", colors[0])

# Count the occurrences of an item in the tuple
count_red = colors.count("red")
print("Count of 'red':", count_red)

# Index of an item in the tuple
index_green = colors.index("green")
print("Index of 'green':", index_green)

# Length of the tuple
length = len(colors)
print("Length of the tuple:", length)

# Minimum and Maximum values in a tuple of numbers
numbers = (5, 2, 9, 1, 7)
print("Numbers:", numbers)
print("Minimum value:", min(numbers))
print("Maximum value:", max(numbers))

# Slicing a tuple
sliced_colors = colors[1:3]  # Get the second and third colors
print("Sliced Colors:", sliced_colors)