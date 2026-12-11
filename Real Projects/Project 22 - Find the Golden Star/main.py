# Project 22 - Find the Golden Star
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com
#   Project 22 - Find the Golden Star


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
