# Project 12 - Gross Pay with Functions
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com
#   Project 12 - Gross Pay with Functions
#   Starting code: Project 6 - Gross Pay with Overtime

hour = input("Enter Hours: ")
rate = input("Enter Rate: ")
hour = float(hour)
rate = float(rate)

if hour < 40:
    pay = round(hour*rate,2)
else:
    overtime = hour - 40
    pay = (rate * 40.0) + (1.5 * rate * overtime)

print(f"Pay: {pay}")
