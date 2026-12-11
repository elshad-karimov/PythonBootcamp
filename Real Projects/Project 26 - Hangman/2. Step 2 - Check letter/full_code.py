# Step 2 - Check letter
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

# TODO-1: Check if the letter is already guessed
guessed_letters = []
if guess in guessed_letters:
    print("You have already guessed this letter!")
else:
    guessed_letters.append(guess)

# TODO-2: Check if the guessed letter is in secret_word (first version)
# for letter in secret_word:
#     if guess == letter:
#         print("Exist")
#     else:
#         print("Not exist")

# TODO-3: Replace the blanks with the guessed letter
for position in range(length_word):
    letter = secret_word[position]
    if guess == letter:
        blanks[position] = letter

print(blanks)
