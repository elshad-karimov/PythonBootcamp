# Project 40 - Quiz using Files

## Instruction

Create a separate multiple-choice quiz about capital cities for every student, with the questions in a random order, and an answer key for each quiz.

1. Read the countries and their capitals from `country_data.txt`.
2. Ask how many questions each quiz has and how many students there are.
3. For each student create `questions<N>.txt` and `answers<N>.txt`.
4. Write each question with 4 options (one correct, three random wrong capitals).
5. Write the correct letter of every question to the answer file.
6. Before creating new quizzes, delete all old `.txt` files except `country_data.txt` (using `os.listdir()` and `os.unlink()`).

Run `main.py` from this folder so it finds `country_data.txt`.
