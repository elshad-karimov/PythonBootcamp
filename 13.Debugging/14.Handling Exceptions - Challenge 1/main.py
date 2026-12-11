# Handling Exceptions - Challenge 1
# Keep asking for a number, print the sum of its digits.
# If a non numeric value is entered, print "The value is not numeric".

while True:
    number = input("Enter a number: ")
    sum_of_digits = 0
    try:
        for digit in number:
            sum_of_digits += int(digit)
    except ValueError:
        print("The value is not numeric")
    else:
        print(f"Sum of digits of {number} is {sum_of_digits}")
    finally:
        break   # the lecture adds this to show finally; remove it to keep asking forever
