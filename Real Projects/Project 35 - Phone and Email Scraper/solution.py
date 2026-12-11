# Project 35 - Phone and Email Scraper
import re
from data import text

# TODO 1: Create regex for phone numbers
# 555-0000
# 415-555-1234
# (415) 555-1234
# 415-555-1234 ext 12345
# 415-555-1234 ext. 12345
# 415-555-1234 x12345
phone_regex = re.compile(r'''(
    (\d{3}|\(\d{3}\))?               # area code (optional)
    (\s|-)?                          # first separator
    \d{3}                            # first 3 digits
    -                                # separator
    \d{4}                            # last 4 digits
    (\s*(ext|x|ext\.)\s*\d{2,5})?    # extension (optional)
)''', re.VERBOSE)

# TODO 2: Create regex for email
# some.thing+_@appmillers.com
email_regex = re.compile(r'''
    [a-zA-Z_.+]+      # name part
    @                 # @ symbol
    [a-zA-Z_.+]+      # domain part
''', re.VERBOSE)

# TODO 3: Extract phone numbers and emails from text
extracted_phone_numbers = phone_regex.findall(text)
all_phone_numbers = []
for phone_number in extracted_phone_numbers:
    all_phone_numbers.append(phone_number[0].strip())  # strip the leading separator space

extracted_emails = email_regex.findall(text)

# TODO 4: Print the phone numbers and emails, each in a new line
result = '\n'.join(all_phone_numbers) + '\n' + '\n'.join(extracted_emails)
print(result)
