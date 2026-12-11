# Translate to Pig Latin (before refactoring)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

# English to Pig Latin
message = input("Enter English message to translate into Pig Latin: ")
message_list = message.split()
pig_latin = []
vowels = ("a", "e", "i", "o", "u", "y")

for word in message_list:
    # Separate the non letters at the beginning of the word
    prefix_non_letters = ""
    while len(word) > 0 and not word[0].isalpha():
        prefix_non_letters += word[0]
        word = word[1:]
    if len(word) == 0:
        pig_latin.append(prefix_non_letters)
        continue

    # Separate the non letters at the end of the word
    suffix_non_letters = ""
    while not word[-1].isalpha():
        suffix_non_letters += word[-1]
        word = word[:-1]

    # Remember if the word was in uppercase or title case
    was_upper = word.isupper()
    was_title = word.istitle()
    word = word.lower()

    # Words that start with a consonant
    prefix_consonant = ""
    if not word[0] in vowels:
        prefix_consonant += word[0]
        word = word[1:]

    if prefix_consonant != "":
        word += prefix_consonant + "ay"
    else:
        word += "yay"

    # Set the word back to uppercase or title case
    if was_upper:
        word = word.upper()
    if was_title:
        word = word.title()

    # Add the non letters back to the start and end of the word
    pig_latin.append(prefix_non_letters + word + suffix_non_letters)

print(" ".join(pig_latin))
