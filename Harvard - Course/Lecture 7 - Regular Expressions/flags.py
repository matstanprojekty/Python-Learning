import re

text = """Start here
middle line
End here"""

# Matches from "Start" to "End" across multiple lines, ignoring case
match = re.search(r"^start.*end$", text, re.IGNORECASE | re.DOTALL)