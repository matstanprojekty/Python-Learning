def users_input():
    while True:
        word_to_cipher = input("Give a word to cipher it: ")
        if word_to_cipher.isalpha():
            break
        print("Invalid input")

    while True:
            number = (input("How many index you want to go: "))
            if number.isdigit():
                number = int(number)
                break
            print("Invalid input")

    ciphered_word = cipher(word_to_cipher, number)
    print(f"Ciphered word is: {ciphered_word}")

def cipher(word, shift):
    ciphered_word = ""
    for i in word:
        new_value = ord(i) + shift
        ciphered_word += chr(new_value)
    return ciphered_word

users_input()