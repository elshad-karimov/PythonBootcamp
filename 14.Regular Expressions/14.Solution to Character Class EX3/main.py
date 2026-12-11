# Solution to Character Class EX3
import re


def check_char(text):
    charRe = re.compile(r'[a-zA-Z0-9]')
    mo = charRe.findall(text)
    return mo


print(check_char("ABCDEFabef1250"))
print(check_char("*&%@#{"))
