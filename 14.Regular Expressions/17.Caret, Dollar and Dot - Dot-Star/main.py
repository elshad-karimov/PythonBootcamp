# Caret, Dollar and Dot / Dot-Star
import re

# ^ -> the match has to occur at the beginning of the text
begin_hello_regex = re.compile(r'^Hello')
mo = begin_hello_regex.search('Hello there')
print(mo)
mo = begin_hello_regex.search('You said Hello there')
print(mo)  # None

# $ -> the match has to occur at the end of the text
end_world_regex = re.compile(r'world$')
print(end_world_regex.search('Hello world'))
print(end_world_regex.search('Hello world. Welcome'))  # None
print(end_world_regex.search('Hello world. Welcome world'))

# Using caret and dollar together -> the entire text has to match
all_digits_regex = re.compile(r'^\d+$')
mo = all_digits_regex.search('4234567898765432123456789')
print(mo)
mo = all_digits_regex.search('42345678987654x32123456789')
print(mo)  # None

# Using dot (.) -> any character except newline
regex_object = re.compile(r'.ad')
mo = regex_object.findall('The love you download still is equal to the love you upload')
print(mo)
regex_object = re.compile(r'.{1,2}ad')
print(regex_object.findall('The love you download still is equal to the love you upload'))
regex_object = re.compile(r'.{1,3}ad')
print(regex_object.findall('The love you download still is equal to the love you upload'))
regex_object = re.compile(r'.{1,5}ad')
print(regex_object.findall('The love you download still is equal to the love you upload'))
regex_object = re.compile(r'.{1,7}ad')
print(regex_object.findall('The love you download still is equal to the love you upload'))

# Using dot star (.*) -> anything
text = 'Make: BMW Model: X5'
car_regex = re.compile(r'Make: (.*) Model: (.*)')
mo = car_regex.findall(text)
print(mo)

# Dot star greedy and non greedy
text = '<Hello world> welcome>'
regex_pattern = re.compile(r'<(.*)>')
print(regex_pattern.search(text))
regex_pattern = re.compile(r'<(.*?)>')
print(regex_pattern.search(text))

# Dot and the newline character
new_text = 'I love Python\nI enjoy learning it using online Python for Everyone course'
print(new_text)
regex = re.compile(r'.*')
mo = regex.search(new_text)
print(mo)
regex = re.compile(r'.*', re.DOTALL)
mo = regex.search(new_text)
print(mo)

# Ignore case sensitive
vowel_regex = re.compile(r'[aeiou]')
print(vowel_regex.findall('I love Python'))
vowel_regex = re.compile(r'[aeiouAEIOU]')
print(vowel_regex.findall('I love Python'))
vowel_regex = re.compile(r'[aeiou]', re.IGNORECASE)
print(vowel_regex.findall('I love Python'))
vowel_regex = re.compile(r'[aeiou]', re.I)
print(vowel_regex.findall('I love Python'))
