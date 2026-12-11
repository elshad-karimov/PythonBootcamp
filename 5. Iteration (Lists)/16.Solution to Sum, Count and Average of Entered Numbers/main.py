# Solution to Sum, Count and Average of Entered Numbers
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com


def check_for_float(p_input):
    try:
        value = float(p_input)                # Only allows input floats
        return value
    except (ValueError, TypeError):
        print("Error, please enter numeric input")
        return False


count = 0                                 # Initializes values
total = 0.0
average = 0.0

while True:                               # Stays in loop until break
    input_number = input("Enter a number: ")
    if input_number == "done":
        break                             # Exits the while loop

    number = check_for_float(input_number)
    if not number:
        continue

    count += 1                            # Counter
    total = total + number                # Running total

# Ensures count is not 0 which would cause division by zero
if count != 0:
    average = total / count               # Computes the average

print(total, count, average)
