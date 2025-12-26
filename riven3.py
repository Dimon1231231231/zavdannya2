# Ввід рядка
text = input("Введіть рядок зі слів, розділених пробілами: ")

# Розбиваємо на слова (враховуємо кілька пробілів)
words = text.strip().split()

# Загальна кількість слів
total_words = len(words)

# Кількість унікальних слів (незалежно від регістру — якщо потрібно, закоментити lower())
unique_words = len(set(word.lower() for word in words))

# Додатково: виводимо статистику по частоті кожного слова
from collections import Counter
frequency = Counter(word.lower() for word in words)

print(f"Загальна кількість слів: {total_words}")
print(f"Кількість унікальних слів: {unique_words}")
print("\nСтатистика частоти слів:")
for word, count in frequency.most_common():
    print(f"'{word}' — {count} раз(ів)")