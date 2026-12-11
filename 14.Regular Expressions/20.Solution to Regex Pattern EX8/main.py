# Solution to Regex Pattern EX8
import data, re


def extract_email(text):
    regex = re.compile(r'[a-z]+@[a-z]+\.com')
    mo = regex.findall(text)
    return mo


print(extract_email(data.text))

# Another way: \w also matches digits, e.g. test1@appmillers.com
regex = re.compile(r'\w+@\w+\.com')
print(regex.findall(data.text))
