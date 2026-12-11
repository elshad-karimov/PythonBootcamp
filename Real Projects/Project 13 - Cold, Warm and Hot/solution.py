# Project 13 - Cold, Warm and Hot
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com
#   Project 13 - Cold, Warm and Hot


def check_temp(temp):
    if temp > 28:
        return "Hot"
    elif temp >= 18 and temp <= 28:
        return "Warm"
    else:
        return "Cold"


temperature = int(input("Enter temperature: "))
print(check_temp(temperature))
