# Separate non Letters from beginning of the word
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

# English to Pig Latin
message = input("Enter English message to translate into Pig Latin: ")
message_list = message.split()
pig_latin = []

# print("a".isdigit())
# print("a".isalpha())

for word in message_list:
    # Separate the non letters at the beginning of the word
    prefix_non_letters = ""
    while len(word) > 0 and not word[0].isalpha():
        prefix_non_letters += word[0]
        word = word[1:]
    if len(word) == 0:
        pig_latin.append(prefix_non_letters)
        continue
    print(prefix_non_letters)
    print(word)

print(pig_latin)
