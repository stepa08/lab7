import re

text = input("Введите текст:") # Вводим текст
allNum = 0 # Хранит сумму всех чисел в тексте

numbers = re.findall(r"\d+(?:\.\d+)?", text) # Находим все числа (деятичные дроби тоже)

# Проходимся по числам из списка numbers, записывам их сумму в allNum
for num in numbers:
    print(num)
    allNum += float(num)

# Выводим итоговое значение
print(f"Сумма: {allNum}")