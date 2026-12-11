# re Substitution Functions
import re

# re.sub(pattern, repl, string, count=0, flags=0)
# Substitution by string
custom_string = 'foo.145.bar.987.baz'
result_string = re.sub(r'\d+', '#', custom_string)
print(result_string)
print(custom_string)  # the original string is unchanged

result_string = re.sub(r'[a-z]+', '*', custom_string)
print(result_string)

# Numbered backreferences in the replacement string
result_string = re.sub(r'(\w+)\.145\.bar\.987\.(\w+)',
                       r'\2.145.bar.987.\1',
                       custom_string)
print(result_string)

# Named backreferences: \g<name>
result_string = re.sub(r'(?P<w1>\w+)\.145\.bar\.987\.(?P<w2>\w+)',
                       r'\g<w2>.145.bar.987.\g<w1>',
                       custom_string)
print(result_string)

# Numbered backreferences with \g<number>
result_string = re.sub(r'(\w+)\.145\.bar\.987\.(\w+)',
                       r'\g<2>.145.bar.987.\g<1>',
                       custom_string)
print(result_string)

# \g<1> avoids ambiguity when a literal digit follows the backreference
custom_string = 'foo 123 bar'
# re.sub(r'(\d+)', r'\10', custom_string)  # error: invalid group reference 10
result_string = re.sub(r'(\d+)', r'\g<1>0', custom_string)
print(result_string)

# No match -> the original string is returned
print(re.sub(r'\d+', '#', 'foo bar'))


# Substitution by function
def f(match_object):
    s = match_object.group(0)  # the whole matching string
    if s.isdigit():
        return str(int(s) * 10)
    else:
        return s.upper()


result_string = re.sub(r'\w+', f, 'foo.bar.10.baz.20')
print(result_string)

# count parameter
result_string = re.sub(r'\w+', 'xxx', 'foo.bar.baz.qux', count=2)
print(result_string)
result_string = re.sub(r'\w+', 'xxx', 'foo.bar.baz.qux')
print(result_string)

# re.subn(pattern, repl, string, count=0, flags=0) -> (new_string, number_of_subs)
print(re.subn(r'\w+', 'xxx', 'foo.bar.baz.qux', count=2))
print(re.subn(r'\w+', 'xxx', 'foo.bar.baz.qux'))
print(re.subn(r'\w+', f, 'foo.bar.10.baz.30'))
