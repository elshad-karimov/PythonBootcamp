# Step 4 - Track Lives
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import random

word_list = ["UDEMY", "APPMILLERS", "PYTHON"]
secret_word = random.choice(word_list)
length_word = len(secret_word)
# print(secret_word)

blanks = []
for _ in range(length_word):
    blanks.append("_")

guessed_letters = []
lives = 6
end_game = False
while not end_game:
    guess = input("Guess a letter: ").upper()

    if guess in guessed_letters:
        print("You have already guessed this letter!")
        continue
    else:
        guessed_letters.append(guess)

    for position in range(length_word):
        letter = secret_word[position]
        if guess == letter:
            blanks[position] = letter
        # Wrong: "else: lives -= 1" here would take a life for every other letter of the word

    # TODO-1: reduce lives outside the for loop
    if guess not in secret_word:
        lives -= 1

    # TODO-2: stop the game when lives reaches 0
    if lives == 0:
        end_game = True
        print("You lose!")

    # TODO-3: print blanks as a string
    print(" ".join(blanks))

    if "_" not in blanks:
        end_game = True
        print("You win.")
