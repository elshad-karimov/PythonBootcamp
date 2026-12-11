# Project 29 - Quiz App

## Instruction

A two-player quiz about dictionaries.

1. Import the logo and the questions, and print the logo.
2. Ask for the two players' names (separated by a space) and start with the first player.
3. For every question the current player has 2 attempts. Typing `skip` moves to the next question. A correct answer adds 1 to the player's score. Answers are not case sensitive.
4. After every question switch to the other player.
5. When all questions are answered, print the winner (or a draw) and ask if the players want to see the correct answers.

## Questions and answers

| Question | Answer |
|---|---|
| A mapping from a set of keys to their corresponding values. | Dictionary |
| Another name for a key-value pair. | Item |
| An object that appears in a dictionary as the first part of a key-value pair. | Key |
| An object that appears in a dictionary as the second part of a key-value pair. | Value |
| A loop inside another loop. | Nested loop |
| A dictionary that is an element of another dictionary. | Nested dictionary |

## Hint

Save the questions in a separate file `questions.py` as a nested dictionary:
`{1: {"question": "...", "answer": "..."}, 2: {...}}`

## Folders

| Folder | What it has |
|---|---|
| `1. Project Setup - Create Questions Dictionary` | `questions.py`, `main.py` (accessing the nested dictionary) |
| `2. Check Answers, Switch Players, Find Winner and Answers` | the complete game before refactoring |
| `3. Optimize the Program` | final game with the `greeting` and `print_correct_answers` functions |
