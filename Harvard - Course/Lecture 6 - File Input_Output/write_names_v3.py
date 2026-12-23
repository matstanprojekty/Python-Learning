name = input("What's your name?: ")

with open("names.txt", "a") as file:
    file.write(f"{name}\n")

# this method assures that the file will be closed automatically if there are extra lines of code then