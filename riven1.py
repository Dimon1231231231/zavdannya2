import random

# Ввід кількості елементів
n = int(input("Введіть кількість елементів n: "))

# Генерація списку з n випадкових дійсних чисел (наприклад, від -100 до 100)
original = [random.uniform(-100, 100) for _ in range(n)]

# Зберігаємо оригінальні індекси разом з значеннями
indexed = [(value, idx) for idx, value in enumerate(original)]

# Сортуємо за значенням
sorted_indexed = sorted(indexed)

# Знаходимо елементи, у яких новий індекс > старого
result = []
for new_pos, (value, old_pos) in enumerate(sorted_indexed):
    if new_pos > old_pos:
        result.append(value)

# Вивід
print("Оригінальний список:", [round(x, 3) for x in original])
if result:
    print("Числа, що збільшили свій номер:", [round(x, 3) for x in result])
else:
    print("Таких чисел немає")