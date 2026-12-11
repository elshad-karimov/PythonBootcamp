# Step 4 - Track Lives (starter code)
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

guessed_letters = []
end_game = False
while not end_game:
    guess = input("Guess a letter: ").upper()

    if guess in guessed_letters:
        print("You have already guessed this letter!")
        continue
    else:
        guessed_letters.append(guess)
    print(guessed_letters)

    for position in range(length_word):
        letter = secret_word[position]
        if guess == letter:
            blanks[position] = letter

    print(blanks)

    if "_" not in blanks:
        end_game = True
        print("You win.")

# TODO-1: Create a lives variable and set it to 6. If the guessed letter is not
#         one of the letters in secret_word, reduce lives by 1.

# TODO-2: When lives reaches 0, stop the game and print "You lose!"

# TODO-3: Print blanks as a string (letters separated by spaces) instead of a list.
