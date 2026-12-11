# Project 21 - Bill Roulette
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com
#   Project 21 - Bill Roulette

import random

names_string = input("Input everyone's name, separated by a comma: ")
names = names_string.split(", ")

number_of_items = len(names)
random_choice = random.randint(0, number_of_items - 1)
person_who_will_pay = names[random_choice]

print(f"{person_who_will_pay} is going to buy the meal today!")
