import re

name = input("What's your name? ").strip()
if matches := re.search(r"^(.+), *(.+)$", name): # walrus operator (assign a value and sends back Bollean value)
    name = matches.group(2) + " " + matches.group(1)
print(f"hello, {name}")