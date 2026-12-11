# Greedy and Non Greedy Matches
import re

# Greedy (default): match as many characters as possible
regex = re.compile(r'a?')
mo = regex.search('aaaa')
print(mo)
print(regex.findall('aaaa'))

regex = re.compile(r'a*')
print(regex.findall('aaaa'))

regex = re.compile(r'a+')
print(regex.findall('aaaa'))

regex = re.compile(r'a{1,3}')
print(regex.findall('aaaa'))

# Non greedy: add ? after the quantifier to match as few characters as possible
regex = re.compile(r'a??')
print(regex.search('aaaa'))
print(regex.findall('aaaa'))

regex = re.compile(r'a*?')
print(regex.findall('aaaa'))

regex = re.compile(r'a+?')
print(regex.findall('aaaa'))
print(regex.search('aaaa'))

# Curly braces: between two and six digits
digit_regex = re.compile(r'(\d){2,6}')
mo = digit_regex.search('123456789')
print(mo)  # greedy -> 123456

digit_regex = re.compile(r'(\d){2,6}?')
mo = digit_regex.search('123456789')
print(mo)  # non greedy -> 12

# findall with greedy and non greedy patterns
print(re.findall(r'\d{2,6}', '123456789'))
print(re.findall(r'\d{2,6}?', '123456789'))
