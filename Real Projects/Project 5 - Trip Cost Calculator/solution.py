#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com
#   Project 5 - Trip Cost Calculator

print("Welcome to the Trip Cost Calculator!")
number_days = int(input("How many days will you stay? "))
hotel_price = float(input("How much does hotel cost per night? $"))
flight_cost = float(input("How much does flight cost? $"))
car_rent = float(input("If you need rental car please enter the price otherwise enter zero. $"))
other_expenses = float(input("Enter other possible expenses $"))
total_cost = number_days * hotel_price + flight_cost + car_rent * number_days + other_expenses
print(f"Total Cost: ${total_cost}")