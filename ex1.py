def count_words(text: str) -> int:
    """Подсчитывает количество слов в тексте."""
    return len(text.split()) # Разделяем по пробелам

text = input("Введите текст: ") # Принимаем ввод
print(f"Количество слов: {count_words(text)}")

import re 
def count_words_clean(text: str) -> int:
    """Подсчитывает слова, игнорируя пунктуацию."""
    words = re.findall(r'\b\w+\b', text) # Ищем слова
    return len(words) # Возвращаем количество

text = "Привет, мир! Как дела?"
print(f"Слов (с пунктуацией): {count_words(text)}")
print(f"Слов (без пункуации): {count_words_clean(text)}")