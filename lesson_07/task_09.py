# Задача 9 Чек с ценами справа · Со звёздочкой

# Программа спрашивает названия и цены двух товаров и выводит чек: товары, черту и итог.
# Каждая строка чека — ровно 24 символа.
# Названия прижаты к левому краю, цены и итог — к правому.
# Итог вычисляется программой.

# ПРИМЕР ВВОДА
# Хлеб
# 250
# Молоко
# 960

# ПРИМЕР ВЫВОДА
# Первый товар: Хлеб
# Его цена: 250
# Второй товар: Молоко
# Его цена: 960
# Хлеб 250
# Молоко 960
# ------------------------
# Итого 1210

first_item = input("Первый товар: ")
first_item_price = input("Его цена: ")
first_item_gap = 24 - len(first_item) - len(first_item_price)

second_item = input("Второй товар: ")
second_item_price = input("Его цена: ")
second_item_gap = 24 - len(second_item) - len(second_item_price)

total_len = 24 - len(str(first_item_price + second_item_price) + "Итого")

print(first_item, " " * first_item_gap, first_item_price)
print(second_item, " " * second_item_gap, second_item_price)
print("-" * 24)
print("Итого", " " * total_len, int(first_item_price) + int(second_item_price))
