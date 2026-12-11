# Step 2 - Check letter (starter code)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import random

word_list = ["UDEMY", "APPMILLERS", "PYTHON"]
secret_word = random.choice(word_list)

blanks = []
for _ in secret_word:
    blanks.append("_")
print(blanks)

guess = input("Guess a letter: ").upper()

# TODO-1: Create a guessed_letters list. Add every guess to it and check
#         if the letter was already guessed.

# TODO-2: Check if the letter the player guessed is one of the letters in secret_word.

# TODO-3: If the letter is in secret_word, loop through each position in secret_word
#         and update blanks with the matching letter in its position.
#         e.g. secret_word = "PYTHON", guess = "T" -> ["_", "_", "T", "_", "_", "_"]
