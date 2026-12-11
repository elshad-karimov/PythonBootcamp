## Project 35 - Phone and Email Scraper

# Instructions

Write a Python script which extracts every single phone number and email
address from the text in `data.py`. Use regular expressions.

Phone numbers can come in different (US / Canada) formats:

- The area code is optional and can be written with or without parentheses: `555-0000`, `415-555-1234`, `(415) 555-1234`
- The first separator can be a space or a dash
- Some numbers have an extension: `415-555-1234 ext 12345`, `415-555-1234 ext. 12345`, `415-555-1234 x12345`

Emails have a name part (letters, `.`, `+`, `_`), the `@` symbol and a domain part.

# TODO

1. Create regex for phone numbers
2. Create regex for email
3. Extract phone numbers and emails from text
4. Print the phone numbers and emails, each in a new line

# Example output

~~~
415-555-1234
415-555-4242 ext 12345
(212) 555-0199
555-0000
(646) 555-7788 ext. 321
718 555-3434 x4567
555-9876 x89
john.smith@example.com
emily_johnson@appmillers.com
michael+news@example.org
sarah.davis@mail.example.net
info@appmillers.com
laura@example.dev
support@example.com
~~~

The full code is in `solution.py`.
