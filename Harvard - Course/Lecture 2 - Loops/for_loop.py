for _ in range(3): # this sign says that this (_) variable is not used later. It is just for the loop to work properly (pythonic style)
    print("meow")

print("meow\n" * 3, end="") # multiplication of a word is like concatenating it into one long string which can not be separated by (sep)

while True: # it will loop until the postive value
    n = int(input("What's n?: "))
    if n > 0:
        break # going out of the loop

for _ in range(n):
    print("meow")

