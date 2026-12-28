import re

email = input("What's your email? ").strip()

if re.search(r"^\w+@(\w+\.)?\w+\.(edu|com)$", email, re.IGNORECASE): # raw string (the best for regex)
    print("Valid")
else:
    print("Invalid")

