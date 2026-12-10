import re

def validate_email(email: str) -> bool:
    pattern = r'^[\w.+-]+@[\w-]+\.[\w.-]+$' # Паттерн для email
    return bool(re.match(pattern, email)) # Проверяем совпадение

def validate_phone(phone: str) -> bool: 
    pattern = r'^\+?7[\s-]?\(?\d{3}\)?[\s-]?\d{3}[\s-]?\d{2}$' # Паттерн телефона
    return bool(re.match(pattern, phone)) # Проверяем совпадение

def validate_url(url: str) -> bool:
    pattern = r'^https?://[\w.-]+\.[a-z]{2,}(/[\w./-]*)?$' # Паттерн для URL
    return bool(re.match(pattern, url)) # Проверяем совпадение 

# Тестовые данные
test = [
    ("email", "ivan@example.com", validate_email),
    ("email", "invalid@", validate_email),
    ("phone", "+7 (999) 123-45-67", validate_phone),
    ("url", "https://example.com", validate_url),
    ("url", "not-a-url", validate_url),
]

# Проверка тестовых данных
for type_, value, validator in test:
    result = "yes" if validator(value) else "no"
    print(f"{result} {type_}: {value}")