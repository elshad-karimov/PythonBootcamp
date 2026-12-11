# What is Regular Expression?

custom_string = "abcd1234efgh456"

# Searching for a fixed substring
print("123" in custom_string)
print("125" in custom_string)
print(custom_string.find("123"))
print(custom_string.index("123"))


# Checking a phone number WITHOUT regular expressions
def is_phone_number(p_string):
    if len(p_string) != 12:
        return False  # not phone number size
    for i in range(0, 3):
        if not p_string[i].isdecimal():
            return False  # area code is missing
    if p_string[3] != "-":
        return False  # missing first dash
    for i in range(4, 7):
        if not p_string[i].isdecimal():
            return False  # missing first digits
    if p_string[7] != "-":
        return False  # missing second dash
    for i in range(8, 12):
        if not p_string[i].isdecimal():
            return False  # last digits missing
    return True


print(is_phone_number("415-555-1234"))
print(is_phone_number("415-555-A234"))

text = "This is my number 415-555-1234 and the office number is 415-555-9999"
is_p_number = False
for i in range(0, len(text)):
    text_piece = text[i:i + 12]
    if is_phone_number(text_piece):
        print(f"Phone number is found: {text_piece}")
        is_p_number = True
if not is_p_number:
    print("There is not any number")

# Using regular expression
import re

mo = re.search(r"\d", "abcd5efg4")
if mo is None:
    print("There is no match")
else:
    print(mo.group())

mo = re.search(r"\d", "abcdefg")
if mo is None:
    print("There is no match")
else:
    print(mo.group())

mo = re.search(r"\d\d\d-\d\d\d-\d\d\d\d", text)
print(mo.group())

mo = re.findall(r"\d\d\d-\d\d\d-\d\d\d\d", text)
print(mo)
