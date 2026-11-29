# Nested Loop
# A nested loop is a loop inside another loop. It allows you to iterate over multiple sequences simultaneously.

for i in range(3):
    for j in range(3):
        print(f"({i}, {j})")

# Multiplication Table
for i in range(1, 10):
    for j in range(1, 10):
        print(f"{j} x {i} = {i * j}")

    print()  # Print a new line after each row of the multiplication table