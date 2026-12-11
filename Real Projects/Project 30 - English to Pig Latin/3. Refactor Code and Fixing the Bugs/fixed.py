# Fixing the Bugs (final Pig Latin solution)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com


# Separate non letters from the beginning and end of the word
def separate_non_letters(p_word):
    prefix_non_letters = ""
    while len(p_word) > 0 and not p_word[0].isalpha():
        prefix_non_letters += p_word[0]
        p_word = p_word[1:]

    suffix_non_letters = ""
    # Bug fix 1: the word has only non letters (e.g. "1234")
    if len(p_word) == 0:
        return prefix_non_letters, suffix_non_letters, p_word

    while not p_word[-1].isalpha():
        suffix_non_letters += p_word[-1]
        p_word = p_word[:-1]
    # Bug fix 2: the suffix was collected from the end, so reverse it back
    suffix_non_letters = suffix_non_letters[::-1]

    return prefix_non_letters, suffix_non_letters, p_word


# Translate pig latin
def translate_pig_latin(p_word):
    prefix_consonant = ""
    if not p_word[0] in vowels:
        prefix_consonant += p_word[0]
        p_word = p_word[1:]

    if prefix_consonant != "":
        p_word += prefix_consonant + "ay"
    else:
        p_word += "yay"
    return p_word


# English to Pig Latin
message = input("Enter English message to translate into Pig Latin: ")
message_list = message.split()
pig_latin = []
vowels = ("a", "e", "i", "o", "u", "y")

for word in message_list:
    # Separate the non letters at the beginning and end of the word
    prefix_non_letters, suffix_non_letters, word = separate_non_letters(word)
    if word == "":
        pig_latin.append(prefix_non_letters)
        continue

    # Remember if the word was in uppercase or title case
    was_upper = word.isupper()
    was_title = word.istitle()
    word = word.lower()

    # Translate to pig latin
    word = translate_pig_latin(word)

    # Set the word back to uppercase or title case
    if was_upper:
        word = word.upper()
    if was_title:
        word = word.title()

    # Add the non letters back to the start and end of the word
    pig_latin.append(prefix_non_letters + word + suffix_non_letters)

print(" ".join(pig_latin))
