# Step 3 - Guess Letter Again using While Loop (starter code)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import random

word_list = ["UDEMY", "APPMILLERS", "PYTHON"]
secret_word = random.choice(word_list)
length_word = len(secret_word)

blanks = []
for _ in range(length_word):
    blanks.append("_")
print(blanks)

guess = input("Guess a letter: ").upper()

guessed_letters = []
if guess in guessed_letters:
    print("You have already guessed this letter!")
else:
    guessed_letters.append(guess)

for position in range(length_word):
    letter = secret_word[position]
    if guess == letter:
        blanks[position] = letter

print(blanks)

# TODO-1: Using a while loop, let the player guess again if the current guess
#         was guessed before.

# TODO-2: In the same while loop, let the player keep guessing until there is
#         no blank ("_") left in blanks. Then print "You win."
