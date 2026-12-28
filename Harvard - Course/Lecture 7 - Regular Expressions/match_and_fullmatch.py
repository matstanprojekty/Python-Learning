import re

wzorzec = r"\d{3}"  # dokładnie 3 cyfry

# 1. Ciąg idealny
print(re.match(wzorzec, "123"))      # <re.Match object; span=(0, 3), match='123'>
print(re.fullmatch(wzorzec, "123"))  # <re.Match object; span=(0, 3), match='123'>

# 2. Ciąg z dodatkowymi znakami na końcu
print(re.match(wzorzec, "123abc"))      # <re.Match object; span=(0, 3), match='123'>
print(re.fullmatch(wzorzec, "123abc"))  # None

# 3. Ciąg ze znakami przed wzorcem
print(re.match(wzorzec, "abc123"))      # None
print(re.fullmatch(wzorzec, "abc123"))  # None