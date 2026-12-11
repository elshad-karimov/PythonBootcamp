# Project 16 - Fizz Buzz Game
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com
#   Project 16 - Fizz Buzz Game

for num in range(1, 101):
    # Check "both" first, otherwise 35 would stop at the "divisible by 5" branch
    if num % 5 == 0 and num % 7 == 0:
        print("FizzBuzz")
    elif num % 5 == 0:
        print("Fizz")
    elif num % 7 == 0:
        print("Buzz")
    else:
        print(num)
