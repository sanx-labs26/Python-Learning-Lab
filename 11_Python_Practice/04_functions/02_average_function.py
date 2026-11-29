# Average Functions

def calculate_average(numbers):
    if len(numbers) == 0:
        return None

    return sum(numbers)/len(numbers)

marks = [65,96,49,80,48]

average = calculate_average(marks)

print("Average:",average)