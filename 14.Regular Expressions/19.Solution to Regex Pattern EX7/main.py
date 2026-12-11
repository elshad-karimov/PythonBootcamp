# Solution to Regex Pattern EX7
import re


def text_match(text):
    regex = re.compile(r'c.+e$', re.I)
    text_list = text.split()
    result = []
    for i in text_list:
        mo = regex.findall(i)
        result.extend(mo)
    return result


text = 'I come to CTRE every year'
print(text_match(text))

# Shorter way using a word boundary (\b), covered in the upcoming lectures
print(re.findall(r'c\w+e\b', text, re.I))
