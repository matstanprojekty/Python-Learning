import winreg

def main():
    value = input("Prosze podać nazwę do zaszyfrowania: ")
    number = int(input("Proszę podać wartość początkowego przesunięcia: "))
    encrypted_U1 = panning(value, number)
    print("Po U1 (wartości 0-255): ", ", ".join(str(x) for x in encrypted_U1))

    machine_id = get_windows_machine_id()
    final_cipher = mix_with_id(encrypted_U1, machine_id)
    print("Nazwa zaszyfrowana: ", ", ".join(str(x) for x in final_cipher))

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
        return ("Lack of ID")

# ponowne wykorzystanie kodu ASCII
def WIN_ascii(maschine_id):
    result = []
    for value in maschine_id:
        ascii_value = ord(value) % 256
        result.append(ascii_value)

    return result

# końcowa wartość czyli sumowanie U1 z ASCII od Maschine ID
def mix_with_id(encrypted_values, machine_ID):
    final_result = []
    index_of_encrypted_value = 0
    for U1_num in encrypted_values:
        id_num = machine_ID[index_of_encrypted_value]
        final_result.append((U1_num + id_num) % 256)
    return final_result

main()
