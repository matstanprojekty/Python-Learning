def main():
    height = int(input("The number of rows: "))
    width = int(input("The number of columns: "))
    print_wall(height, width)

def print_wall(height, width):
    wall = []  # Holds ALL rows
    for _ in range(height):
        row = []
        for _ in range(width):
            row.append("#")
        wall.append(row)  # Save the completed row into the wall

    # Now 'wall' holds the whole grid: [['#', '#'], ['#', '#'], ['#', '#']]
    for row in wall:
        print("".join(row))

main()

# In everyday Python conversation, people often say "array" when they actually mean a list, because Python does not have a built-in basic array syntax like C or Java. However, technically, lists and arrays are two different data structures in Python.