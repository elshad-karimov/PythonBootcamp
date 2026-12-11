# Regex Pattern EX8

Write a Python function to extact the email addresses from the given string.

```python
text = """From test@appmillers.com Wen Jan  5 09:14:16 2022\nFrom info@appmillers.com Wen Jan  5 09:14:16 2022\nFrom elshad@appmillers.com Wen Jan  5 \nFrom redy@appmillers.com Wen Jan  5 \nFrom info@appmillers.com Wen Jan  5 """
```
**Example Input **

```python
extract_email(text)
```
**Example Output **

```python
['test@appmillers.com', 'info@appmillers.com', 'elshad@appmillers.com', 'redy@appmillers.com', 'info@appmillers.com']
```

