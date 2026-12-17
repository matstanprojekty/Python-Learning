import math

def inquiry():
    while True:
        key_value = input("Give a key: ")
        value_to_cipher = input("What's the value you want to cipher?: ")

        if value_to_cipher.isalpha():
            result = cipher(value_to_cipher, key_value)
            break
        print("Invalid input!")

    print(f"Ciphered word is: {result}")

def cipher(value, key):
    grid = []
    index = 0
    col = len(key)
    rows = math.ceil(len(value) / col)

    for r in range(rows):
        row = []
        for _ in range(col):
            if index < len(value):
                row.append(value[index])
            else:
                row.append("_")
            index += 1
        grid.append(row)

    columns = []
    for c in range(col):
        col_text = ""
        for r in range(rows):
            col_text += grid[r][c]
        columns.append(col_text)

    return "".join(columns)

inquiry()