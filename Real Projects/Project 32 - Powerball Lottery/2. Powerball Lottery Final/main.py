# Powerball Lottery - the code BEFORE the final lecture's fix (it keeps playing after a win, see fixed.py)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

import random
# from ascii_art import logo
# print(logo)

# Step 1: Ask the player to enter the first five numbers
while True:
    print("Enter 5 different numbers from 1 to 69, with spaces between them.")
    print("(For example: 5 17 23 42 50)")
    response = input("> ")
    numbers = response.split()
    if len(numbers) != 5:
        print("Please enter 5 numbers, separated by spaces.")
        continue

    try:
        for i in range(5):
            numbers[i] = int(numbers[i])
    except ValueError:
        print("Please enter numbers, like 27, 35, or 62.")
        continue

    out_of_range = False
    for number in numbers:
        if not (1 <= number <= 69):
            out_of_range = True
    if out_of_range:
        print("The numbers must all be between 1 and 69.")
        continue

    if len(set(numbers)) != 5:
        print("You must enter 5 different numbers.")
        continue
    break

# Step 2: Ask the player to select the Powerball
while True:
    print("Enter the Powerball number from 1 to 26.")
    response = input("> ")
    try:
        powerball = int(response)
    except ValueError:
        print("Please enter a number, like 3, 15, or 22.")
        continue
    if not (1 <= powerball <= 26):
        print("The Powerball number must be between 1 and 26.")
        continue
    break

# Step 3: Enter the number of times you want to play
while True:
    print("How many times do you want to play? (Max: 1000000)")
    response = input("> ")
    try:
        num_plays = int(response)
    except ValueError:
        print("Please enter a number, like 3, 15, or 22000.")
        continue
    if not (1 <= num_plays <= 1000000):
        print("You can play between 1 and 1000000 times.")
        continue
    break

# Step 4: Run the simulation
price = "$" + str(2 * num_plays)
print(f"It costs {price} to play {num_plays} times, but don't worry.")
print("I'm sure you'll win it all back.")
input("Press Enter to continue...")

possible_numbers = list(range(1, 70))
for i in range(num_plays):
    winning_numbers = random.sample(possible_numbers, 5)
    winning_powerball = random.randint(1, 26)

    all_winning_numbers = ""
    for number in winning_numbers:
        all_winning_numbers += str(number) + " "
    all_winning_numbers += "and " + str(winning_powerball)
    print("The winning numbers are: " + all_winning_numbers.ljust(21), end="")

    if set(numbers) == set(winning_numbers) and powerball == winning_powerball:
        print()
        print("You have won the Powerball Lottery! Congratulations,")
        print("you would be a billionaire if this was real!")
    else:
        print(" You lost.")

print(f"You have wasted {price}")
print("Thanks for playing!")
