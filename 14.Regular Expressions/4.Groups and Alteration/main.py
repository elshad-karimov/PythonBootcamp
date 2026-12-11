# Groups and Alteration
import re

# Raw strings
s = 'Hi\nHow are you?'
print(s)
r_string = r'Hi\nHow are you?'
print(r_string)
# s = 'Hi\xHow are you?'   # SyntaxError: Python tries to treat \x as an escape
r_string = r'Hi\xHow are you?'
print(r_string)

# Creating groups with parentheses
phone_num_regex = re.compile(r'(\d\d\d)-(\d\d\d-\d\d\d\d)')
mo = phone_num_regex.search('This is my number 555-444-7777')
print(mo)
print(mo.group())
print(mo.group(1))  # area code
print(mo.group(2))  # phone number
print(mo.group(0))  # whole match

# Escaping parentheses with a backslash
phone_num_regex = re.compile(r'\(\d\d\d\) (\d\d\d-\d\d\d\d)')
mo = phone_num_regex.search('This is my number (555) 444-7777')
print(mo.group())
print(mo.group(1))

# Pipe character
dis_regex = re.compile(r'dis(agree|allow|array|connect)')
text = 'I disagree with the following statement, disconnect and disallow'
print(dis_regex.search(text))
text = 'Disarray is not what I want, disarray'
print(dis_regex.search(text))
text = 'I like Python and code'
print(dis_regex.search(text))  # None - calling .group() here would raise an error
