# Project 15 - Dice Rolling Simulator
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com
#   Project 15 - Dice Rolling Simulator

import random

roll_again = "yes"

while roll_again == "yes":
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    print(f"Dice 1: {dice1}", f"\nDice 2: {dice2}")
    roll_again = input("Roll the dice again? (yes/no) ")
