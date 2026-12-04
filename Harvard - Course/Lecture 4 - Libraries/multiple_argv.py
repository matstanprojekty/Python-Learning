import sys

# Version 1
if len(sys.argv) < 2:
    sys.exit("Too few arguments")
for arg in sys.argv[1:]: # slicing
    print("hello, my name is", arg)

# Version 2
if len(sys.argv) < 2:
    sys.exit("Too few arguments")
for arg in sys.argv:
    if arg == sys.argv[0]: # omiting the value at index zero
        continue
    else:
        print("hello, my name is", arg)

# list = ["Charlie", "Bob", "Alice", "script.py"]
# print(" ".join(list[::-1])) # reverse of the list 

# Slicing never alters your original list - it always creates and returns a brand-new list with the chopped items.
