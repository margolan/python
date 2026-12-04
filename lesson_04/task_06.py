# ================
# Задание 6
# ================

cup1 = input("Что в левой чашке? ")
cup2 = input("Что в правой чашке? ")

print(f"Слева: {cup1} | Справа: {cup2}")

change_cups = cup1
cup1 = cup2
cup2 = change_cups

print(f"Слева: {cup1} | Справа: {cup2}")
