# Pass Satement
# The pass statement is a null operation; it does nothing when executed. It is often used as a placeholder in situations where a statement is syntactically required but no action is desired. It allows you to create empty code blocks without causing syntax errors. 

for i in range(5):
    if i % 2 == 0:
        pass  # Placeholder for future code
    else:
        print(i)

print("Loop completed with pass statement.")