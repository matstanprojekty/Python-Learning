def main():
    height = int(input("The number of rows: "))
    width = int(input("The number of columns: "))
    print_wall(height, width)

def print_wall(height, width):
    for x in range(height):
        for y in range(width):
            print("#", end="")
        print() # just to use the keyword of this function (end=\n) and go to the next line
    print(f"The created wall has dimensions: {x+1} and {y+1}")


main()