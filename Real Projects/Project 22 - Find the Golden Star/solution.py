# Project 22 - Find the Golden Star
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com
#   Project 22 - Find the Golden Star

import random


def print_map(p_map):
    # Prints the nested list as a map with row and column numbers
    print("      1    2    3")
    for row_number, row in enumerate(p_map, start=1):
        print("{}   {}".format(row_number, "   ".join(row)))


map1 = [["⬜️", "⬜️", "⬜️"],
        ["⬜️", "⬜️", "⬜️"],
        ["⬜️", "⬜️", "⬜️"]]

print("This is our initial map:")
print_map(map1)

# Place the golden star in a random place (index starts from 0)
gold_horizontal = random.randint(0, 2)   # row number
gold_vertical = random.randint(0, 2)     # column number
map1[gold_horizontal][gold_vertical] = "⭐️"

# The user counts rows and columns from 1, so add 1 to each coordinate
gold_position = str(gold_horizontal + 1) + str(gold_vertical + 1)

position = input("What do you think: where is the Golden Star in the map? ")

if gold_position == position:
    print("Congratulations !!! You have found the Golden STAR!")
else:
    horizontal = int(position[0])
    vertical = int(position[1])
    map1[horizontal - 1][vertical - 1] = "❌"
    print("Unfortunately, you couldn't find it.")

print_map(map1)
