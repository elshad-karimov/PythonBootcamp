# Blind Auction Bug Fix - the code BEFORE the fix (it has a bug, see fixed.py)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import os


def clear():
    # The lecture used "from replit import clear", which only works on Replit.
    # This does the same on Windows, macOS and Linux.
    os.system("cls" if os.name == "nt" else "clear")

from ascii_art import logo


def find_highest_amount(p_bids):
    highest_bid = 0
    bidder_name = ""
    for key, value in p_bids.items():
        if value > highest_bid:
            highest_bid = value
            bidder_name = key
    print(f"The winner is {bidder_name} with a bid of ${highest_bid}")


# Sample dictionary used while writing the function:
# bids = {"Elshad": 100, "Renard": 150}

print(logo)

bids = {}
bidding_finished = False

while not bidding_finished:
    name = input("What is your name?: ")
    # BUG: input() returns a string, so comparing it with 0 in
    # find_highest_amount raises:
    # TypeError: '>' not supported between instances of 'str' and 'int'
    bid_amount = input("What is your bid amount?: $")
    bids[name] = bid_amount
    should_continue = input("Are there any other bidders? (Y/N) ")
    if should_continue == "N":
        bidding_finished = True
        find_highest_amount(bids)
    elif should_continue == "Y":
        clear()
