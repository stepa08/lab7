import re

text = input("Введите текст:") # Вводим текст
allNum = 0 # Хранит сумму всех чисел в тексте
pattern = r'[-+]?\d+(?:[.,]\d+)?' # паттерн который ищет целые числа, десятичные дроби (разделенные запятой и точокой)

numbers = re.findall(pattern, text) # Находим все числа (деятичные дроби тоже)

for num in numbers:
    normalized = num.replace(',','.')
    allNum += float(normalized)

# Выводим итоговое значение
print(f"Сумма: {allNum}")