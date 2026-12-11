# More on Regex Groups
import re

# A simple group
regex = re.compile(r'(bar)')
mo = regex.search('foo bar baz')
print(mo)
regex = re.compile(r'bar')
print(regex.search('foo bar baz'))

# A quantifier after a group applies to the whole group
regex = re.compile(r'(bar)+')
print(regex.search('foo bar baz'))
print(regex.search('foo barbar baz'))
print(regex.search('foo barbarbar baz'))
regex = re.compile(r'bar+')
print(regex.search('foo barbarbar baz'))
print(regex.search('foo barrr baz'))

# 2 to 4 occurrences of bar or baz, optionally followed by qux
regex = re.compile(r'(ba[rz]){2,4}(qux)?')
print(regex.search('bazbarbazqux'))
print(regex.search('bazbarbaz'))
print(regex.search('bazbar'))

# Nested groups
regex = re.compile(r'(foo(bar)?)+(\d\d\d)?')
mo = regex.search('foofoobar')
print(mo)

# Capturing groups: groups() and group()
print(mo.groups())

regex = re.compile(r'(\w+),(\w+),(\w+)')
mo = regex.search('foo,qux,bar')
print(mo.groups())
print(mo.group(1))
print(mo.group(2))
print(mo.group(3))
print(mo.group(0))
print(mo.group())
print(mo.group(2, 3))
print(mo.group(1, 2, 3))
