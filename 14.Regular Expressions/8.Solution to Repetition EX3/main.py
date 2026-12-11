# Solution to Repetition EX3
import re

text = '''Lovers in love
Lovers in love
Love, love, love, love, love
Love, love, love, love, love
Love, love, love, love, love
Love, love, love, love, love
Lovers loving love just like these lovers are loving love in love
Lovers loving love just like these lovers are loving love in love'''

# Words: Love, love, Lovers, lovers


# Version 1: split the text into words and search each word
def text_match_v1(text):
    regex_pattern = re.compile(r'(L|l)ove(rs)?')
    text_list = text.split()
    count = 0
    for word in text_list:
        mo = regex_pattern.search(word)
        if mo != None:
            count += 1
    return count


# Version 2 (official solution): findall returns every match
def text_match(text):
    regex_pattern = re.compile(r'((l|L)ove(rs)?)')
    mo = regex_pattern.findall(text)
    count = len(mo)
    return count


print(text_match_v1(text))
print(text_match(text))
