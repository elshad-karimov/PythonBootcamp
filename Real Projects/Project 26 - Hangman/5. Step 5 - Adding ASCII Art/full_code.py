# Step 5 - Adding ASCII Art
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import random

hangman_stages = [r'''
  +---+
  |   |
  |   O
  |  /|\  
  |  / \ 
  |    
==========
''', r'''
  +---+
  |   |
  |   O
  |  /|\  
  |  / 
  |    
==========
''', r'''
  +---+
  |   |
  |   O
  |  /|\  
  |  
  |    
==========
''', r'''
  +---+
  |   |
  |   O
  |  /| 
  |  
  |    
==========''', r'''
  +---+
  |   |
  |   O
  |   |
  |  
  |    
==========
''', r'''
  +---+
  |   |
  |   O
  |   
  |  
  |    
==========
''', r'''
  +---+
  |   |
  |   
  |   
  |  
  |    
==========
''']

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

    if guess not in secret_word:
        lives -= 1

    if lives == 0:
        end_game = True
        print("You lose!")

    print(" ".join(blanks))
    # TODO-2: print the ASCII art for the lives left
    print(hangman_stages[lives])

    if "_" not in blanks:
        end_game = True
        print("You win.")

    # TODO-1: ask the player to play again
    if end_game:
        ask = input("Do you want to play again? (Y/N)")
        if ask == "Y":
            secret_word = random.choice(word_list)
            blanks.clear()
            length_word = len(secret_word)
            for _ in range(length_word):
                blanks.append("_")
            end_game = False
            guessed_letters.clear()
            lives = 6
        else:
            print("See you next time!")
