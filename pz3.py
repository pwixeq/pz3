rus = 'абвгдеёжзийклмнопрстуфхцчшщъыьэюя'
rus_up = rus.upper()
eng = 'abcdefghijklmnopqrstuvwxyz'
eng_up = eng.upper()
special_chars = '!@#$%^&*()-_=+[]{}|;:,.<>?/~` '
all = rus + rus_up + eng + eng_up + special_chars

def cezar_encrypt(text, shift):
    result = ''
    for char in text:
        if char in all:
            position = all.find(char)
            new_position = (position + shift) % len(all)
            new_char = all[new_position]
            result += new_char
        else:
            result += char
    return result

def cezar_decrypt(text, shift):
    return cezar_encrypt(text, -shift)

def atbash_encrypt(text):
    result = ''
    for char in text:
        if char in all:
            position = all.find(char)
            new_position = len(all) - position - 1
            new_char = all[new_position]
            result += new_char
        else:
            result += char
    return result

def atbash_decrypt(text):
    return atbash_encrypt(text)

if __name__ == '__main__':
    message = input('Введи сообщение для шифрования: ')
    shift = int(input('Введите сдвиг для шифра Цезаря: '))
    print(f'Что шифруем:{message}')

    cezar_encrypted = cezar_encrypt(message, shift)
    print(f'Шифровка Цезарем: {cezar_encrypted}')

    cezar_decrypted = cezar_decrypt(cezar_encrypted, shift)
    print(f'Расшифровка Цезаря: {cezar_decrypted}')

    atbash_encrypted = atbash_encrypt(message)
    print(f'Шифровка Атбашем: {atbash_encrypted}')

    atbash_decrypted = atbash_decrypt(atbash_encrypted)
    print(f'Расшифровка Атбаша: {atbash_decrypted}')