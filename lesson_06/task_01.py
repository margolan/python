# Команда 3 Время прибытия

# Блок 1 Ввод. Заголовок и три вопроса: час и минута отправления, время в пути в минутах.
# Всё — целые числа.

# Блок 2 Сколько в пути.
# • Время в пути — в часах и минутах. Минут в ответе меньше 60

# Блок 3 Когда приедем.
# • Время прибытия — в часах и минутах. Часов меньше 24: после полуночи счёт начинается
# заново.
# • Последняя строка: сколько раз поезд проедет полночь.
# ВЫВОД

# === ВРЕМЯ ПРИБЫТИЯ ===
# Отправление, часы: 21
# Отправление, минуты: 50
# В пути, минут: 200
# В пути: 3 ч 20 мин
# Прибытие: 1 ч 10 мин
# Переходов через полночь: 1

departure_hour = int(input("\n\nОтправление, часы: "))
departure_minute = int(input("Отправление, минуты: "))
departure_total = departure_hour * 60 + departure_minute

time_in_trip = int(input("В пути, минут: "))
time_in_trip_days = time_in_trip // 1440
time_in_trip_hours = time_in_trip % 1440 // 60
time_in_trip_minutes = time_in_trip % 60

print(f"\nВ пути: {time_in_trip_days} д {time_in_trip_hours} ч {time_in_trip_minutes} мин\n\n=========================\n")

arrival_day = (departure_total + time_in_trip) // 1440
arrival_hour = (departure_total + time_in_trip) % 1440 // 60
arrival_minute = (departure_total + time_in_trip) % 1440 % 60

print(f"Прибытие: {arrival_hour} час {arrival_minute} минут")
print(f"Переходов через полночь: {arrival_day}")
