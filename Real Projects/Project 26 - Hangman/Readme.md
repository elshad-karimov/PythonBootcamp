# Project 26 - Putting Everything Together (Hangman)

## Instruction

Build the Hangman game step by step:

1. Pick a random secret word, show one blank (`_`) for every letter and ask the player to guess a letter.
2. Check if the letter was already guessed and, if the letter is in the secret word, replace the blanks with it.
3. Use a `while` loop so the player keeps guessing until there are no blanks left ("You win.").
4. Track lives: the player has 6 lives and loses one for every wrong letter. At 0 lives print "You lose!". Print the blanks as a string.
5. Add ASCII art for every number of lives and ask the player if they want to play again.
6. Optimize: move the ASCII art and the word list into their own modules, print the logo and clear the screen after every guess.

## Folders

Each step folder has `start.py` (the code at the start of the lecture with the TODOs) and `full_code.py` (the code at the end of the lecture).
`6. Optimize the Program` is the final game: `main.py`, `ascii_art.py`, `hangman_words.py`.

Note: the lectures used `from replit import clear`, which only works on Replit. The final `main.py` uses a small `clear()` function built with the `os` module instead.
