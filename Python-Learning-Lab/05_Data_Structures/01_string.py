# String

name = "SanX"
course = "Data Science & Data Analytics"

print("STRING OPERATIONS")
print("----------------------")

# String Capitalization
capitalized_name = name.capitalize()
print("Capitalized Name:", capitalized_name)

# String Concatenation
full_info = name + " - " + course
print("Full Information:", full_info)

# String Length
length = len(full_info)
print("Length of Full Information:", length)

# Uppercase and Lowercase
uppercase_info = full_info.upper()
lowercase_info = full_info.lower()
print("Uppercase Information:", uppercase_info)
print("Lowercase Information:", lowercase_info)

# String Slicing
sliced_info = full_info[0:18]  # Get the first 18 characters
print("Sliced Information:", sliced_info)

# Find
index = full_info.find("Data")
print("Index of 'Data':", index)

# Replace
replaced_info = full_info.replace("Data Analytics", "Machine Learning")
print("Replaced Information:", replaced_info)

# Split
split_info = full_info.split(" & ")
print("Split Information:", split_info)