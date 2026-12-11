# More on Grouping Constructs
import re

regex = re.compile(r'(\w+),(\w+),(\w+)')
mo = regex.search('foo,qux,bar')
print(mo)
print(mo.groups())
print(mo.group(1))

# Named groups: (?P<name>...)
regex = re.compile(r'(?P<w1>\w+),(?P<w2>\w+),(?P<w3>\w+)')
mo = regex.search('foo,qux,bar')
print(mo.group('w1'))
print(mo.group('w2'))
print(mo.group('w3'))
print(mo.group(3))  # numbers still work

# Backreference by number
regex = re.compile(r'(\w+),\1')
print(regex.search('foo,foo'))

# Backreference by name: (?P=name)
regex = re.compile(r'(?P<w1>\w+),(?P=w1)')
print(regex.search('foo,foo'))
print(regex.search('foo,qux'))  # None

# Non-capturing group: (?:...)
regex = re.compile(r'(\w+),(?:\w+),(\w+)')
mo = regex.search('foo,qux,bar')
print(mo)
print(mo.group(1))
print(mo.group(2))  # bar - the middle group was not captured
print(mo.groups())
# mo.group(3) would raise IndexError: no such group
