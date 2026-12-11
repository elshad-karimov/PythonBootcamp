# Metacharacters
import re

# \d matches any decimal digit
mo = re.search(r'\d\d\d', 'abc123def')
print(mo)
mo = re.search(r'\d\d\d', 'abc456ghi')
print(mo)
mo = re.search(r'\d\d\d', 'abcdef')
print(mo)  # None - no three consecutive digits

# . (dot) matches any character except a newline
mo = re.search('1.5', 'test123')
print(mo)  # None
mo = re.search('1.5', 'test1h5')
print(mo)
mo = re.search('1.5', 'test145')
print(mo)

# Ordinary characters match only themselves
mo = re.search('test', 'we are testing metacharacters')
print(mo)
