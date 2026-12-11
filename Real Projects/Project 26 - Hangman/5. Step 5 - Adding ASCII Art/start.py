# Step 5 - Adding ASCII Art (starter code)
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

    if "_" not in blanks:
        end_game = True
        print("You win.")

# TODO-1: When the game ends, ask the player if they want to play again.
#         If yes, restart the game. Otherwise print "See you next time!"

# TODO-2: Print the ASCII art from hangman_stages that matches the number of lives left.
