import re

name = input("What's your name? ").strip()
if"," in name:
    last, first = re.split(r", ?", name)
    name = f"{first} {last}"
print(f"hello, {name}")