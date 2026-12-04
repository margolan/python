# ================
# Задание 10
# ================

racer1 = input('Первое место: ')
racer2 = input('Второе место: ')
racer3 = input('Третье место: ')

print(f'Старт: {racer1}, {racer2}, {racer3}')

change_position = racer1
racer1 = racer3
racer3 = racer2
racer2 = change_position

print(f'Круг1 : {racer1}, {racer2}, {racer3}')

racer1, racer2, racer3 = racer3, racer1, racer2

print(f'Круг2 : {racer1}, {racer2}, {racer3}')
