# Regex Matching with Flags
import re

# re.IGNORECASE (re.I)
regex = re.compile(r'a+')
mo = regex.search('aaAAA')
print(mo)
# Common mistake: the 2nd argument of a compiled pattern's search() is the start
# position, not flags. re.IGNORECASE == 2, so this just starts searching at index 2.
mo = regex.search('aaAAA', re.IGNORECASE)
print(mo)
# Pass flags to re.search() (or to re.compile()) instead
mo = re.search(r'a+', 'aaAAA', re.IGNORECASE)
print(mo)
mo = re.search(r'A+', 'aaAAA', re.I)
print(mo)

# re.MULTILINE (re.M)
custom_string = 'foo\nbar\nbaz'
print(custom_string)
print(re.search(r'^foo', custom_string))
print(re.search(r'^bar', custom_string))  # None
print(re.search(r'foo$', custom_string))  # None
print(re.search(r'foo$', custom_string, re.MULTILINE))
print(re.search(r'^bar', custom_string, re.MULTILINE))
print(re.search(r'^baz', custom_string, re.M))
print(re.search(r'^baz', custom_string))  # None

# re.DOTALL (re.S) - dot matches the newline too
print(re.search(r'foo.bar', custom_string))  # None
print(re.search(r'foo.bar', custom_string, re.DOTALL))
print(re.search(r'foo.bar', custom_string, re.S))

# re.VERBOSE (re.X) - whitespace and comments inside the pattern
regex_phone = r'^(\(\d{3}\))?\s*\d{3}[-.]\d{4}$'
print(re.search(regex_phone, '313-1234'))
print(re.search(regex_phone, '(123)313-1234'))
print(re.search(regex_phone, '(123) 313.1234'))

regex_phone = r'''^            # Start of string
(\(\d{3}\))?                 # Optional area code
\s*                          # Optional whitespace
\d{3}                        # Three-digit prefix
[-.]                         # Separator character
\d{4}                        # Four-digit line number
$                            # End of string
'''
print(re.search(regex_phone, '(123) 313-1234'))  # None without VERBOSE
print(re.search(regex_phone, '(123) 313-1234', re.VERBOSE))
print(re.search(regex_phone, '(123) 313-1234', re.X))

# With VERBOSE, whitespace in the pattern is ignored
print(re.search(r'foo bar', 'foo bar', re.VERBOSE))  # None
print(re.search(r'foo bar', 'foo bar'))

# re.DEBUG - prints debugging information about the compiled pattern
print(re.search(r'foo.bar', 'fooxbar', re.DEBUG))

# re.ASCII, re.UNICODE and re.LOCALE specify the character encoding
print(re.findall(r'\w+', 'café naïve', re.ASCII))
print(re.findall(r'\w+', 'café naïve', re.UNICODE))
