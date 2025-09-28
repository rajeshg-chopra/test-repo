"""Module providing a function printing python version."""

import requests

r = requests.get("https://google.com", timeout=10)
print(r.status_code)
# print(r.text)
