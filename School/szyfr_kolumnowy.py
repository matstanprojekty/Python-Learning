import math
def user_input():
    while True:
        value = input("Word to cipher: ")
        if value.isalpha():
            break
        print("Invalid Input")

    while True:
        number = input("What's the number of squares to move?: ")
        if number.isdigit() and int(number) > 0:
            number = int(number)
            break
        print("Invalid input")

    ciphered_word = cipher(value, number)
    print(f"Ciphered word is: {ciphered_word}")

def cipher(word_to_cipher, columns):
    if len(word_to_cipher) <= 1:
        return word_to_cipher

    cols = columns
    rows = math.ceil(len(word_to_cipher) / cols)
    array = [[" " for _ in range(cols)] for _ in range(rows)]

    for index, char in enumerate(word_to_cipher):
        r = index // cols
        c = index % cols
        array[r][c] =  char

    result = ""
    for c in range(cols):
        for r in range(rows):
            result += array[r][c]

    return result
user_input()

    