# Blind Auction Implementation
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import os


def clear():
    # The lecture used "from replit import clear", which only works on Replit.
    # This does the same on Windows, macOS and Linux.
    os.system("cls" if os.name == "nt" else "clear")

from ascii_art import logo

print(logo)

bids = {}
bidding_finished = False

while not bidding_finished:
    name = input("What is your name?: ")
    bid_amount = input("What is your bid amount?: $")
    bids[name] = bid_amount
    should_continue = input("Are there any other bidders? (Y/N) ")
    if should_continue == "N":
        bidding_finished = True
    elif should_continue == "Y":
        clear()

# Next lecture: find the highest bid and print the winner.
