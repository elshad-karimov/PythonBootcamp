# Character Classes
import re

# \d is a shortcut for (0|1|2|3|4|5|6|7|8|9)
phone_regex = re.compile(r'\d\d\d-\d\d\d-\d\d\d\d')
phone_regex_alt = re.compile(r'(0|1|2|3|4|5|6|7|8|9)(0|1|2|3|4|5|6|7|8|9)(0|1|2|3|4|5|6|7|8|9)-'
                             r'(0|1|2|3|4|5|6|7|8|9)(0|1|2|3|4|5|6|7|8|9)(0|1|2|3|4|5|6|7|8|9)-'
                             r'(0|1|2|3|4|5|6|7|8|9)(0|1|2|3|4|5|6|7|8|9)(0|1|2|3|4|5|6|7|8|9)(0|1|2|3|4|5|6|7|8|9)')
print(phone_regex.search('My number is 415-555-1234').group())
print(phone_regex_alt.search('My number is 415-555-1234').group())

# \d -> any digit from 0 to 9
regex = re.compile(r'\d')
mo = regex.search('abc5df')
print(mo)

# \w -> any letter, digit or underscore
regex = re.compile(r'\w')
mo = regex.search('-(.b%&*1$#c@e!')
print(mo)
mo = regex.findall('-(.b%&*1$#c@e!')
print(mo)

# \W -> anything that is NOT a letter, digit or underscore
regex = re.compile(r'\W')
print(regex.findall('-(.b%&*1$#c@e!'))

# \s -> any space, tab or newline character
regex = re.compile(r'\s')
print(regex.search('foobar'))
print(regex.search('foo bar'))
print(regex.findall('foo bar\n\t'))

# \S -> anything that is NOT a space, tab or newline
regex = re.compile(r'\S')
print(regex.findall('foo bar\n\t'))

# Combining character classes
text = '''The use of 1234 to say I love you comes from the following idea.
I have 1 thing 2 say, 3 words 4 you.'''

regex = re.compile(r'\d+\s\w+')
mo = regex.findall(text)
print(mo)
