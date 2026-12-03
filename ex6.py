import re

text = "ар2 04рфп й 34еркоафй й34 кп8н 4ей 4р е234"
allNum = 0

numbers = re.findall(r"\d+", text)

for num in numbers:
    allNum += int(num)

print(f"Сумма: {allNum}")