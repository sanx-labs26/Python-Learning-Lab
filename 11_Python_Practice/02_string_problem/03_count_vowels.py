# Count Vowels

text = input("Enter a String:")

vowels = "aeiou"
count = 0

for character in text.lower():
    if character in vowels:
        count += 1

print("Number of Vowels:",count)