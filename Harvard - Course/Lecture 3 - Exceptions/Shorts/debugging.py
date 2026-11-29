def user_inquiry():
    rows = int(input("How many rows?: "))
    playground(rows)

def playground(rows):
    x = 1 
    for _ in range(rows):
        for _ in range(rows - x):
            print(" ", end="")
        for _ in range(x):
            print("#", end="")
        x += 1
        print()

user_inquiry()