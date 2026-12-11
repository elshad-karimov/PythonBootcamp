# How to Decrypt Data? (debugged solution)
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']


def decrypt(p_message, p_shift_number):
    message = ""
    for char in p_message:
        if char in alphabet:
            position = alphabet.index(char)
            old_position = position - p_shift_number
            # Bug fix 1: loop back to the end of the alphabet (works for any shift number)
            while old_position < 0:
                old_position = old_position + 26
            letter = alphabet[old_position]
            message += letter
        else:
            # Bug fix 2: keep spaces and special characters as they are
            message += char
    return f"The decoded message is {message}"


cipher_message = input("Enter your message:\n").upper()
shift_number = int(input("Enter the shift number:\n"))

decoded_message = decrypt(cipher_message, shift_number)
print(decoded_message)
