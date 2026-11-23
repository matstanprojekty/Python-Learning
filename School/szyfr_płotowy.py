def user_input():
    while True:
        value = input("What's the word to cipher?: ")
        if value.isalpha():
            break
        print("Invalid Input")

    while True:
        number = input("What's the number of squares to move?: ")
        if number.isdigit():
            number = int(number)
            break
        print("Invalid input")

    ciphered_word = cipher(value, number)
    print(f"Ciphered word is: {ciphered_word}")

def cipher(word_to_cipher, shift):
    if shift <= 1 or shift >= len(word_to_cipher):
        return word_to_cipher

    rows = shift
    cols = len(word_to_cipher)
    rail = [["" for _ in range(cols)] for _ in range(rows)]

    current_row = 0
    going_down = False

    for col, char in enumerate(word_to_cipher):
        rail[current_row][col] = char

        if current_row == 0 or current_row == rows - 1:
            going_down = not going_down

        current_row += 1 if going_down else -1

    ciphered_new = ""
    for row in rail:
        ciphered_new += "".join(row)

    print("\nWizualizacja szyfru:")
    for row in rail:
        linia_do_wyswietlenia = ""  

        for char in row:
            if char != "":
                linia_do_wyswietlenia = linia_do_wyswietlenia + char + " "
            else:
                linia_do_wyswietlenia = linia_do_wyswietlenia + ". "
        print(linia_do_wyswietlenia)

    return ciphered_new
user_input()
        