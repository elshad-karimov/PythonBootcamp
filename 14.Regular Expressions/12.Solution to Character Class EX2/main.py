# Solution to Character Class EX2
import re


def extract_date(url):
    return re.findall(r'(\d{4})/(\d{1,2})/(\d){1,2}', url)


url = 'https://www.apmillers.com/news/daily/wp/2022/02/02/regular-expressions-patterns/'
print(extract_date(url))
