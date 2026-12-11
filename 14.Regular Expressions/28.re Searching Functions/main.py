# re Searching Functions
import re

# re.search(regex, string, flags=0) - scans a string for a regex match
mo = re.search(r'(\d+)', 'foo123bar')
print(mo)
mo = re.search(r'[a-z]+', 'FOO123BAR')
print(mo)  # None
mo = re.search(r'[a-z]+', 'FOO123BAR', flags=re.IGNORECASE)
print(mo)

# re.match(regex, string, flags=0) - looks for a match at the beginning of the string
print(re.search(r'\d+', 'foo123bar'))
print(re.match(r'\d+', 'foo123bar'))  # None
print(re.match(r'\d+', '123bar'))

custom_string = 'foo\nbar\nbaz'
print(re.search(r'^foo', custom_string))
print(re.search(r'^bar', custom_string))  # None
print(re.search(r'^bar', custom_string, re.M))
print(re.match(r'foo', custom_string))
print(re.match(r'bar', custom_string))  # None
print(re.match(r'bar', custom_string, re.M))  # None - MULTILINE does not affect match()

# re.fullmatch(regex, string, flags=0) - the regex must match the entire string
print(re.fullmatch(r'\d+', '123test'))  # None
print(re.fullmatch(r'\d+', '123'))
print(re.fullmatch(r'\d+', '987654'))

# re.findall(regex, string, flags=0) - list of all non-overlapping matches
print(re.findall(r'(\w+)', 'foo,bar,baz'))
print(re.findall(r'(\w+),(\w+)', 'foo,bar,baz,qux'))  # list of tuples with groups

# re.finditer(regex, string, flags=0) - iterator that yields match objects
print(re.finditer(r'\w+', 'foo,bar,baz'))
for i in re.finditer(r'\w+', 'foo,bar,baz'):
    print(i)
