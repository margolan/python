# Задача 7 До полудня или после · Средняя

# Программа спрашивает время в формате ЧЧ:ММ (с ведущими нулями).
# Если время раньше 12:00 — программа выводит, сколько часов и минут осталось до
# полудня. Иначе — сколько часов и минут прошло после полудня. Ровно 12:00 считается
# «после полудня»: прошло 0 ч 0 мин.
# Проверьте второй случай: на 15:05 программа выводит «После полудня прошло: 3 ч 5
# мин».
# ПРИМЕР ВВОДА
# 09:25
# ПРИМЕР ВЫВОДА
# Время (ЧЧ:ММ): 09:25
# До полудня: 2 ч 35 мин

time_str = input("Время (ЧЧ:ММ): ").strip()

hours = int(time_str[:2])
minutes = int(time_str[3:])
# total_minutes = hours * 60 + minutes
# noon_minutes = 12 * 60
diff = (hours * 60 + minutes) - (12 * 60)

# print("W/o modification:", diff, diff % 60)
# print("Adding minus:", -diff, -diff % 60)
# print("Adding abs():", abs(diff), abs(diff) % 60)

# if total_minutes < noon_minutes:
if diff < 0:
    # diff = noon_minutes - total_minutes
    diff = abs(diff)
    print(f"До полудня: {diff // 60} ч {diff % 60} мин")
else:
    # diff = total_minutes - noon_minutes
    print(f"После полудня прошло: {diff // 60} ч {diff % 60} мин")
