# Задача 9. Какая пицца выгоднее · Со звёздочкой

# Программа спрашивает диаметр и цену двух пицц. Для каждой выведите площадь и цену 100
# см² пиццы. По этим числам напишите в комментарии # в конце программы, какая пицца
# выгоднее.
# • Число π не вписывайте вручную — возьмите его точное значение.
# • Площадь — с одним знаком после точки, цена 100 см² — с двумя.

import math

d1 = float(input("Diam of pizza1 in sm: "))
price1 = float(input("Cost of pizza1: "))
d2 = float(input("Diam of pizza2 in sm: "))
price2 = float(input("Cost of pizza2: "))

s1 = round((math.pi * d1**2) / 4), 2
s2 = round((math.pi * d2**2) / 4), 2

cost100sm_1 = round(price1 / d1 * 100, 2)
cost100sm_2 = round(price2 / d2 * 100, 2)

print(f'diam of pizza1 {round(d1)}')
print(f'price of pizza1 {round(price1)}')
print(f'diam of pizza1 {round(d2)}')
print(f'price of pizza1 {round(price2)}')

print(f'Cost of pizza1 - {cost100sm_1}, cost of pizza2 - {cost100sm_2}')