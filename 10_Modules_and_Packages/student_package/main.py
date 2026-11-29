# Main Packages

from student_package.details import display_details
from student_package.marks import calculate_total,calculate_average

display_details()

total = calculate_total(56,87,98)
average = calculate_average(56,87,98)

print("Total Marks:",total)
print("Average:",average)
