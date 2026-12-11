# Putting Encrypt and Decrypt Together
#   Created by Elshad Karimov
#   Copyright © AppMillers. All rights reserved.
#   www.appmillers.com

alphabet = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']


def encrypt(p_message, p_shift_number):
    cipher_message = ""
    for char in p_message:
        if char in alphabet:
            position = alphabet.index(char)
            new_position = position + p_shift_number
            while new_position > 25:
                new_position = new_position - 26
            new_character = alphabet[new_position]
            cipher_message += new_character
        else:
            cipher_message += char
    return f"The encoded message is {cipher_message}"


def decrypt(p_message, p_shift_number):
    message = ""
    for char in p_message:
        if char in alphabet:
            position = alphabet.index(char)
            old_position = position - p_shift_number
            while old_position < 0:
                old_position = old_position + 26
            letter = alphabet[old_position]
            message += letter
        else:
            message += char
    return f"The decoded message is {message}"


from logo import logo
print(logo)

end_program = False
while not end_program:
    encrypt_decrypt = input("Type 'E' to encrypt, type 'D' to decrypt:\n")
    message = input("Enter your message:\n").upper()
    shift_number = int(input("Enter the shift number:\n"))

    if encrypt_decrypt == "E":
        encrypted_message = encrypt(message, shift_number)
        print(encrypted_message)
    elif encrypt_decrypt == "D":
        decrypted_message = decrypt(message, shift_number)
        print(decrypted_message)

    restart = input("Type 'Y' if you want to continue. Otherwise type 'N'\n")
    if restart == "N":
        end_program = True
        print("See you next time")
