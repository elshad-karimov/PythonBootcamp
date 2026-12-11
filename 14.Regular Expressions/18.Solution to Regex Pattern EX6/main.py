# Solution to Regex Pattern EX6
import re


def text_match(text):
    patterns = '^[A-Z]+_[A-Z]+$'
    if re.search(patterns, text):
        return 'Matched'
    else:
        return 'Not matched'


print(text_match("BB_CCAA"))
print(text_match("aabb_DDDEFF"))
print(text_match("ADRGT_BCDEe"))
