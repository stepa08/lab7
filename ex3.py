# функция шифра цезаря
def caesar_cipher(text: str, shift: int) -> str:
    result = [] # Список для всех символов
    for char in text: # Перебираем символы
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            shifted = (ord(char) - base + shift) % 26 + base # Сдвигаем символ
            result.append(chr(shifted)) # Добавляем в список
        else:
            result.append(char) # Оставляем как есть
    return "".join(result) # Собираем строку

original = "Hello, World!"
encrypted = caesar_cipher(original, 3)
print(f"Оригинал: {original}")
print(f"Зашифровано: {encrypted}")

decrypted = caesar_cipher(encrypted, -3)
print(f"Расшифрованно: {decrypted}")
