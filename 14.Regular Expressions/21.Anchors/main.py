# Anchors
import re

# ^ and \A -> match at the start of the string
regex = re.compile(r'^foo')
mo = regex.search('foobar')
print(mo)
regex = re.compile(r'\Afoo')
print(regex.search('foobar'))

# $ and \Z -> match at the end of the string
regex = re.compile(r'bar$')
print(regex.search('foobar'))
regex = re.compile(r'bar\Z')
print(regex.search('foobar'))

# Difference with a trailing newline
regex = re.compile(r'bar$')
print(regex.search('foobar\n'))  # $ still matches before the final newline
regex = re.compile(r'bar\Z')
print(regex.search('foobar\n'))  # None

# A leading newline: neither ^ nor \A match
regex = re.compile(r'^foo')
print(regex.search('\nfoobar'))  # None
regex = re.compile(r'\Afoo')
print(regex.search('\nfoobar'))  # None

# Multi-line text
text = 'foo\nbar\nbaz'
print(text)
print(re.compile(r'^bar').search(text))  # None
print(re.compile(r'\Abar').search(text))  # None
print(re.compile(r'^foo').search(text))
print(re.compile(r'\Afoo').search(text))
print(re.compile(r'baz$').search(text))

# re.MULTILINE (re.M): ^ and $ also match at the start/end of every line
print(re.compile(r'^bar', re.M).search(text))
print(re.compile(r'\Abar', re.M).search(text))  # None - \A ignores MULTILINE
print(re.compile(r'bar$', re.M).search(text))
print(re.compile(r'bar\Z', re.M).search(text))  # None - \Z ignores MULTILINE

# \b -> word boundary
regex = re.compile(r'\bbar')
print(regex.search('foo bar'))
print(regex.search('foobar'))  # None
regex = re.compile(r'foo\b')
print(regex.search('foo bar'))
print(regex.search('foo.bar'))
regex = re.compile(r'\bbar')
print(regex.search('foo.bar'))
print(regex.search('foo@bar'))

# \b on both sides -> whole word
regex = re.compile(r'\bbar\b')
print(regex.search('foo bar baz'))
regex = re.compile(r'\blove\b')
print(regex.search('I love Python'))
regex = re.compile(r'\bl\w{2}e\b')
print(regex.search('I love Python'))
regex = re.compile(r'\bl\w+e\b')
print(regex.search('I love Python'))
print(regex.search('I like Python'))

# \\b -> a literal backslash followed by b
regex = re.compile(r'\\bl\w+e\\b')
print(regex.search('I like Python'))  # None

# \B -> NOT a word boundary
regex = re.compile(r'\Bfoo\B')
print(regex.search('foo'))  # None
print(regex.search('.foo.'))  # None
print(regex.search('barfoobaz'))
