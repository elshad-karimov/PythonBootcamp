#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com


def add_odd_numbers():
    total = 0
    for number in range(1, 101, 2):
        total += number
    return total

print(add_odd_numbers())