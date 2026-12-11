# re Utility Functions
import re

# re.split(pattern, string, maxsplit=0, flags=0)
result = re.split(r'\s*[,;/]\s*', 'foo,bar  ;  test / python')
print(result)

# With a capturing group the delimiters are included in the list
regex = r'(\s*[,;/]\s*)'
string = 'foo,bar  ;  test / python'
result = re.split(regex, string)
print(result)

# Process the tokens and join the string back with the same delimiters
for i, s in enumerate(result):
    if not re.fullmatch(regex, s):
        result[i] = f'<{s}>'
print(string)
result = ''.join(result)
print(result)

# Non-capturing group -> delimiters are not included
result = re.split(r'(?:\s*[,;/]\s*)', string)
print(result)

# maxsplit
print(re.split(r'\s*[,;/]\s*', string, maxsplit=2))
print(re.split(r'\s*[,;/]\s*', string, maxsplit=1))

# re.escape(pattern) - escapes every special character
regex = 'foo^bar(baz)|qux'
print(re.match(regex, 'foo^bar(baz)|qux'))  # None - special characters act as metacharacters
regex = r'foo\^bar\(baz\)\|qux'
print(re.match(regex, 'foo^bar(baz)|qux'))
regex = 'foo^bar(baz)|qux'
print(re.escape(regex))
print(re.match(re.escape(regex), 'foo^bar(baz)|qux'))
