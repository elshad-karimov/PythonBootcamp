# Step 6 - Delete Files (final Quiz using Files project)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

# Creates a separate multiple-choice "capital cities" quiz for every student,
# with the questions in a random order, plus an answer key for each quiz.
import os
import random

# Step 6: Delete the old quiz files (every .txt file except country_data.txt)
# so the folder only has the files of the current run.
for file_name in os.listdir():
    if file_name.endswith(".txt") and not file_name.startswith("country_data"):
        os.unlink(file_name)

# Step 1: Read the countries and their capitals from the file into a dictionary
capitals = {}
with open("country_data.txt") as country_file:
    for line in country_file:
        line = line.strip()
        if line:
            country, capital = line.split(",")
            capitals[country] = capital

# Step 2: Ask how many questions each quiz has and how many students (quizzes) there are
number_of_questions = int(input(f"How many questions will be in each quiz? (1-{len(capitals)}) "))
number_of_questions = max(1, min(number_of_questions, len(capitals)))
number_of_students = int(input("How many students are there? "))

for quiz_number in range(1, number_of_students + 1):
    # Step 3: Create the quiz file and the answer key file for this student
    with open(f"questions{quiz_number}.txt", "w") as quiz_file,             open(f"answers{quiz_number}.txt", "w") as answer_file:
        quiz_file.write("Name:\n\nDate:\n\n")
        quiz_file.write(f"Capital Cities Quiz (Form {quiz_number})\n\n")

        # Shuffle the order of the countries
        countries = list(capitals.keys())
        random.shuffle(countries)

        # Step 4: Write each question with 4 options (1 correct, 3 wrong)
        for question_number in range(number_of_questions):
            country = countries[question_number]
            correct_answer = capitals[country]
            wrong_answers = list(capitals.values())
            wrong_answers.remove(correct_answer)
            wrong_answers = random.sample(wrong_answers, 3)
            answer_options = wrong_answers + [correct_answer]
            random.shuffle(answer_options)

            quiz_file.write(f"{question_number + 1}. What is the capital city of {country}?\n")
            for i in range(4):
                quiz_file.write(f"    {'ABCD'[i]}. {answer_options[i]}\n")
            quiz_file.write("\n")

            # Step 5: Write the correct letter to the answer key file
            answer_file.write(f"{question_number + 1}. {'ABCD'[answer_options.index(correct_answer)]}\n")

print(f"Created {number_of_students} quizzes with {number_of_questions} questions each.")
