# Blind Auction Implementation (starter code)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import os


def clear():
    # The lecture used "from replit import clear", which only works on Replit.
    # This does the same on Windows, macOS and Linux.
    os.system("cls" if os.name == "nt" else "clear")


# TODO-1: Show the logo from ascii_art.py
# TODO-2: Ask the bidder for their name
# TODO-3: Ask the bidder for their bid
# TODO-4: Save the name and the bid in a dictionary (name = key, bid = value)
# TODO-5: Ask if there are other bidders. If yes, clear the screen and repeat.
# TODO-6: When there are no more bidders, find the highest bidder and print the winner.
