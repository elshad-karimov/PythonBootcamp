# Backreferences
import re

# \1 matches the same text as group 1
regex = re.compile(r'(\w+),\1')
mo = regex.search('love,love')
print(mo)
mo = regex.search('love,like')
print(mo)  # None
mo = regex.search('like,like')
print(mo)

regex = re.compile(r'([a-z])-\1')
print(regex.search('l-r'))  # None
print(regex.search('l-l'))
print(regex.search('a-a'))
