# Step 1 - Set the Constants
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import sys

# Step 1 - Set constants and ask for bet
# Global constants (Unicode special characters)
HEARTS = chr(9829)    # ♥
DIAMONDS = chr(9830)  # ♦
SPADES = chr(9824)    # ♠
CLUBS = chr(9827)     # ♣
BACKSIDE = "backside"

print(HEARTS, DIAMONDS, SPADES, CLUBS)

# Main program
print("Welcome to BlackJack!")
money = 5000

while True:
    # Check if player has run out of money
    if money <= 0:
        print("It is good that you are not playing with real money.")
        print("Thanks for playing!")
        sys.exit()

    # Ask player to enter their bet
    print("Money:", money)
    # Get bet: we write the get_bet() function in Step 2
    # bet = get_bet(money)
    break  # remove this line in Step 2 (it stops the loop until get_bet() exists)
