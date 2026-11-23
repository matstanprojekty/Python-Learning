def user_input ():
    while True:
        word_to_cipher = input("Give a word to cipher it: ")
        if word_to_cipher.isalpha():
            break
        print("Invlaid Input")

    while True:
        number = (input("How many index you want to go: "))
        if number.isdigit():
            number = int(number)
            break
        print("Invalid input")

    ciphered_word = cipher(word_to_cipher, number)
    print(f"Ciphered word is {ciphered_word}")

def cipher(word, shift):
    ciphered_word = ""
    vowels = ["a", "e", "i", "o", "u"]
    for i in word:
        if i not in vowels:
            new_value = ord(i) + shift
            final_value = chr(new_value)
            ciphered_word += final_value
        else:
            ciphered_word += i
    return ciphered_word

user_input()
            
