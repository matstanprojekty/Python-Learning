def inquiry():
    while True:
        value_to_cipher = input("What's the value you want to cipher?: ")
        move_value = int(input("Give a number of rows: "))

        if value_to_cipher.isalpha():
            result = cipher(value_to_cipher, move_value)
            break
        print("Invalid input!")

    print(f"Ciphered word is: {result}")

def cipher(value, rows):
    value_letters = []
    for letter in value:
        value_letters.append(letter)

    index = 0
    grid = []
    col_sum = len(value)

    for _ in range(rows):
        row = []
        for _ in range(col_sum):
            row = ["."] * col_sum
        grid.append(row)

    current_row = 0
    direction = 1

    for col in range(col_sum):
        grid[current_row][col] = value[col]
        if current_row == 0:
            direction = 1
        elif current_row == rows - 1:
            direction = -1

        current_row += direction

    for row in grid:
        print("".join(row))

    ciphered_rows = []
    for row in grid:
        for char in row:
            if char != ".":
                ciphered_rows.append(char)

    return "".join(ciphered_rows)

inquiry()