# Debugging - Challenge 2 (Gross Pay with Overtime) - fixed
hour = float(input("Enter Hours: "))   # convert the input to a number
rate = float(input("Enter Rate: "))
print(type(40))
print(type(hour))
if hour < 40:
    pay = round(hour * rate, 2)
else:
    overtime = hour - 40
    pay = (rate * 40.0) + (1.5 * rate * overtime)

print(f"Pay: {pay}")
