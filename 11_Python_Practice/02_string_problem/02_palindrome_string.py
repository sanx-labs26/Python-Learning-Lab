# Palindrome String

text = input("Enter a String:")

if text.lower()==text[::-1].lower():
    print("Palindrome")
else:
    print("Not a Palindrome")