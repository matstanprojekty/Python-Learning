import winreg

def main():
    choice = int(input("Podaj rodzaj działania: \n1) Szyfrowanie \n2) Deszyfrowanie\n"))

    if choice == 1:
        value = input("Prosze podać nazwę do zaszyfrowania: ")
        number = int(input("Proszę podać wartość początkowego przesunięcia: "))
        encrypted_U1 = panning(value, number)
        print("Po U1 (wartości 0-255): ", ", ".join(str(x) for x in encrypted_U1))

        machine_id = get_windows_machine_id()
        final_cipher = mix_with_id(encrypted_U1, machine_id)
        print("Wartości liczbowe: ", ", ".join(str(x) for x in final_cipher))
        print("Nazwa zaszyfrowana (HEX): ", to_hex(final_cipher))

    elif choice == 2:
        value = input("Prosze podać szyfrogram (HEX) do deszyfrowania: ").strip()
        number = int(input("Proszę podać wartość początkowego przesunięcia: "))

        cipher_numbers = from_hex(value)
        machine_id = get_windows_machine_id() # wykorzystane przy szyfrowaniu i deszyfrowaniu
        after_id = unmix_id(cipher_numbers, machine_id)
        after_u1 = U1(after_id) # wykorzystane przy szyfrowaniu i deszyfrowaniu
        decrypted_text = unpanning(after_u1, number)

        print("Odszyfrowana nazwa:", decrypted_text)

# SZYFROWANIE
# zwykła zamiana na kod ASCII i upewnienie się, że wartość nie wychodzi poza 256
def panning(value, number):
    empty_array = []
    for letter in value:
        ascii_value = (ord(letter) + number) % 256
        empty_array.append(ascii_value)
    return U1(empty_array)

# wykorzystanie XOR (tutaj U1) w celu negacji naszej wartości ASCII
def U1(new_value):
    u1_values = []
    for num in new_value:
        negated = num ^ 0xFF # negacja
        u1_values.append(negated)
    return u1_values

# wykorzystanie Machine ID Windowsa przy użyciu biblioteki winreg
def get_windows_machine_id():
    try:
        key = winreg.OpenKey(
            winreg.HKEY_LOCAL_MACHINE,
            r"SOFTWARE\Microsoft\Cryptography")
        machine_guid, _ = winreg.QueryValueEx(key, "MachineGuid")
        winreg.CloseKey(key)
        return WIN_ascii(str(machine_guid).strip())
    except OSError:
        return WIN_ascii("Lack of ID")

# ponowne wykorzystanie kodu ASCII - zamiana Maschine ID na ASCII
def WIN_ascii(maschine_id):
    result = []
    for value in maschine_id:
        ascii_value = ord(value) % 256
        result.append(ascii_value)
    return result

# sumowanie U1 z ASCII od Maschine ID
def mix_with_id(encrypted_values, machine_ID):
    final_result = []
    index_of_encrypted_value = 0
    for U1_num in encrypted_values:
        id_num = machine_ID[index_of_encrypted_value]
        final_result.append((U1_num + id_num) % 256)
        index_of_encrypted_value += 1
    return final_result

# końcowa wartość - zamiana na kod szesnastkowy
def to_hex(final_values): 
    hex_result = ""
    for num in final_values:
        hex_result += f"{num:02X}"
    return hex_result

# DESZYFROWANIE

def from_hex(hex_text):
    numbers = []
    for i in range(0, len(hex_text), 2): # przeskoki co 2 (pary)
        pair = hex_text[i:i + 2]
        numbers.append(int(pair, 16)) # zamiana z szestanstkowego na dziesiętny
    return numbers

def unmix_id(cipher_values, machine_ID):
    result = []
    index = 0
    for num in cipher_values:
        id_num = machine_ID[index]
        result.append((num - id_num) % 256)
        index += 1
    return result

def unpanning(negated_U1, user_number):
    letters = []
    for num in negated_U1:
        original_code = (num - user_number) % 256
        letters.append(chr(original_code))
    return "".join(letters)

main()