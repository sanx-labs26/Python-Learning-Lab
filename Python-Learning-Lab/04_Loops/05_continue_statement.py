# Continue Statement
# The continue statement is used to skip the current iteration of a loop and move on to the next iteration. It allows you to bypass certain code within the loop based on a specified condition.    

for i in range(10):
    if i % 2 == 0:
        continue  # Skip the current iteration if i is even
    print(i)

print("Loop completed with continue statement.")