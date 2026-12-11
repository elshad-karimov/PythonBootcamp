# Custom Character Classes
import re

# [] -> a custom set of characters to match
regex_object = re.compile(r'ba[artz]')
mo = regex_object.search('foobarqux')
print(mo)
mo = regex_object.search('foobazqux')
print(mo)
mo = regex_object.search('foobatqux')
print(mo)

# Vowels
vowel_regex = re.compile(r'[aeiou]')
print(vowel_regex.search('foobar'))
# Same thing with the pipe character
vowel_regex = re.compile(r'(a|e|i|o|u)')
print(vowel_regex.search('foobar'))

# Ranges with a dash
lowercase_regex = re.compile(r'[a-z]')
print(lowercase_regex.findall('Hello World'))
lowercase_regex = re.compile(r'[a-d]')
print(lowercase_regex.findall('abcdefgh'))
letters_regex = re.compile(r'[a-zA-Z]')
print(letters_regex.findall('Hi 2 You!'))

# Include capital vowels too
vowel_regex = re.compile(r'[aeiouAEIOU]')
print(vowel_regex.findall('I love Python'))
vowel_regex = re.compile(r'[aeiou]')
print(vowel_regex.findall('I love Python'))

# Two vowels next to each other
vowel_regex = re.compile(r'[aeiouAEIOU]{2}')
print(vowel_regex.findall('I love Python'))
print(vowel_regex.findall('I like eat foods outside'))

# ^ at the start -> negative character class (everything except these)
consonant_regex = re.compile(r'[^aeiouAEIOU]')
print(consonant_regex.findall('I love Python!'))

regex = re.compile(r'[^0-9]')
print(regex.findall('1234a'))

# ^ somewhere else is just a literal
regex = re.compile(r'[0-9^]')
print(regex.findall('1234^a'))
# Escape ^ at the start to make it a literal
regex = re.compile(r'[\^0-9]')
print(regex.findall('1234^a'))
