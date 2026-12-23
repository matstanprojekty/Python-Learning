names = []

with open("names.txt") as file: #1. open the file
    for line in file:   #2. Iterate through all lines
        names.append(line.rstrip()) #3. Add them to the empty list so we can close the file and still have all data in our memory

for name in sorted(names, reverse=True): #4. Here we use that data from the list
    print(f"hello,", name)
