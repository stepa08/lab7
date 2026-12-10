import re

def is_palindrom(text: str) -> bool:
    """Проверяет, является ли строка палиндромом."""
    cleaned = re.sub(r'[^\w]','',text.lower()) # Удаляем спецсимволы
    return cleaned == cleaned[::-1] # Сравниваем с обратной строкой

tests = [
    "А роза упала на лапу Азора",
    "Madam, I'm Adam",
    "Hello, World!",
    "12321",
    "racecar"
]

for text in tests: # Проверка функции по тестам
    result = "палиндром" if is_palindrom(text) else "не палиндром"
    print(f"'{text}' - {result}")