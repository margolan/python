# Задача 8 Узкий чек · Средняя

# Кассовый аппарат печатает чек шириной 17 символов. Программа спрашивает названия и
# цены двух товаров и печатает чек.
# Правила:
# • название занимает ровно 10 символов: длинное обрезается, короткое дополняется пробелами справа;
# • цена занимает 7 символов и прижата к правому краю, цена не длиннее 7 цифр;
# • под товарами — линия из 17 дефисов;
# • в последней строке слово «Итого» и сумма, выровненные так же, как товары и цены.
# Программа должна работать для любых названий, не только для тех, что в примере.
# ПРИМЕР ВВОДА
# Шоколад молочный
# 890
# Сок
# 450
# ПРИМЕР ВЫВОДА
# Первый товар: Шоколад молочный
# Его цена: 890
# Второй товар: Сок
# Его цена: 450
# Шоколад мо 890
# Сок 450
# -----------------
# Итого 1340

first_item = input("Первый товар: ")
first_item_short = first_item[0 : 10 - len(first_item)]
first_item_price = input("Его цена: ")

second_item = input("Второй товар: ")
second_item_price = input("Его цена: ")
second_item_short = second_item[0 : 10 - len(second_item)]

total = int(first_item_price) + int(second_item_price)

print(
    first_item_short,
    " " * (17 - len(first_item_short) - len(first_item_price)),
    first_item_price,
    sep="",
)
print(
    second_item_short,
    " " * (17 - len(second_item_short) - len(second_item_price)),
    second_item_price,
    sep="",
)
print("-" * 17)
print("Итого", " " * (17 - len("Итого") - len(str(total))), total, sep="")
