# Step 1 - Picking a secret word and asking player input
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import random

word_list = ["UDEMY", "APPMILLERS", "PYTHON"]

# TODO-1: Choose a random word from word_list
secret_word = random.choice(word_list)

# TODO-2: Generate and show blanks
blanks = []
length_word = len(secret_word)
# for _ in secret_word:
#     blanks.append("_")
for _ in range(length_word):
    blanks.append("_")
print(blanks)

# TODO-3: Ask the player to guess a letter
guess = input("Guess a letter: ").upper()
print(guess)
