# Optimize the Program (final Quiz App)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import os


def clear():
    # The lecture used "from replit import clear", which only works on Replit.
    # This does the same on Windows, macOS and Linux.
    os.system("cls" if os.name == "nt" else "clear")

from art import logo
from questions import quiz


# Creating a greeting
def greeting(p_question_number):
    print(logo)
    print(f"There are a total of {p_question_number} questions. You can skip a question anytime by typing 'skip'.")
    input("Press any key to get started ")


# For checking the question answer
def check_answer(p_question_number, p_answer, p_attempts, p_player):
    clear()
    correct_answer = quiz[p_question_number]["answer"]
    if correct_answer.lower() == p_answer.lower():
        print(f"Correct answer! \n{p_player}'s score is {player_score[p_player] + 1}")
        return True
    else:
        print(f"Wrong answer! \nYou have {p_attempts - 1} attempts left. \nTry again.")
        return False


# For switching users
def switch_user(p_user_index):
    if p_user_index == 0:
        return 1
    return 0


# Find the winner
def find_winner(p_player1, p_player2):
    if player_score[p_player1] > player_score[p_player2]:
        print(f"{p_player1} won! The score is {player_score[p_player1]}")
    elif player_score[p_player1] < player_score[p_player2]:
        print(f"{p_player2} won! The score is {player_score[p_player2]}")
    else:
        print("It is a draw!")


# Print the correct answers
def print_correct_answers():
    for question_number, nested_dictionary in quiz.items():
        for key, value in nested_dictionary.items():
            print(key + ":", value)


# Execution
greeting(len(quiz))

players = input("Enter two players' names with a space: ")
player_list = players.split(" ")
player_score = dict.fromkeys(player_list, 0)
# Starting with the first player
current_player = player_list[0]

for question in quiz:
    print("--------------------------------")
    print(f"It is {current_player}'s turn")
    attempts = 2
    while attempts > 0:
        print(quiz[question]["question"])
        answer = input("Enter answer (To move to the next question type 'skip'): ")
        if answer == "skip":
            break
        check = check_answer(question, answer, attempts, current_player)
        if check:
            player_score[current_player] += 1
            break
        attempts -= 1

    current_player_index = player_list.index(current_player)
    next_player_index = switch_user(current_player_index)
    current_player = player_list[next_player_index]

find_winner(player_list[0], player_list[1])

show_correct_answers = input("Do you want to see the correct answers? (Y/N) ")
if show_correct_answers == "Y":
    print_correct_answers()
print("Thanks for playing!")
