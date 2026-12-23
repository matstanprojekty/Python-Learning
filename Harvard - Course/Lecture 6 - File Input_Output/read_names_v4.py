with open("names.txt") as file: #1. open the file
    for line in sorted(file):
        print(f"hello,", line.rstrip())
