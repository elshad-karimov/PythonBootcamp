# Reproduce the Bug
# Bug: run it a few times. Sometimes it prints a card, sometimes IndexError: list index out of range.

from random import randint

cards = ["Heart", "Diamond", "Spade", "Club"]


def custom_function():
    random_card = randint(1, 4)
    # random_card = 4   # reproduce the bug every time
    print(cards[random_card])


custom_function()
